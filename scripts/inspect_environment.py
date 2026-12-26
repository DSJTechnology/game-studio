"""Read-only inventory. Does not launch engines, run project code, or modify PATH."""
import argparse
import json
import os
from pathlib import Path
import platform
import shutil
import subprocess
import sys


JS_PACKAGES = (
    "three", "phaser", "playwright", "playwright-core", "vite", "@playwright/test", "esbuild",
    "@babylonjs/core", "@babylonjs/loaders", "babylonjs", "playcanvas", "pixi.js",
    "@dimforge/rapier2d", "@dimforge/rapier2d-compat", "@dimforge/rapier3d",
    "@dimforge/rapier3d-compat", "cannon-es", "react", "react-dom", "@react-three/fiber",
    "@react-three/drei", "postprocessing", "@react-three/postprocessing",
)


def package_inventory(project):
    """Read selected manifests only. Never resolve modules by importing project code."""
    issues, packages, installed = [], {}, []

    def manifest(path):
        try:
            value = json.loads(path.read_text(encoding="utf-8-sig"))
            if isinstance(value, dict):
                return value
        except (OSError, ValueError, RecursionError):
            pass
        issues.append(str(path.relative_to(project)))
        return {}

    root = project / "package.json"
    config = manifest(root) if root.is_file() else {}
    sections = ("dependencies", "devDependencies", "optionalDependencies", "peerDependencies")
    for name in JS_PACKAGES:
        declared = [s for s in sections if isinstance(config.get(s), dict) and name in config[s]]
        path = project / "node_modules" / name / "package.json"
        if not declared and not path.is_file():
            continue
        item = packages[name] = {"declared_in": declared}
        if path.is_file():
            installed.append(name)
            metadata = manifest(path)
            item["version"] = metadata.get("version")
            peers = metadata.get("peerDependencies")
            if isinstance(peers, dict):
                item["peer_ranges"] = {p: peers[p] for p in JS_PACKAGES if p in peers}
    return dict(installed_js=installed, js_packages=packages, unreadable_manifests=issues)


def gpu_names():
    """Query the local OS without launching a graphical session."""
    try:
        if os.name == "nt":
            shell = Path(os.environ["SystemRoot"]) / "System32/WindowsPowerShell/v1.0/powershell.exe"
            command = [str(shell), "-NoProfile", "-NonInteractive", "-Command",
                       "[Console]::OutputEncoding=[Text.Encoding]::UTF8; "
                       "Get-CimInstance Win32_VideoController | Select-Object -ExpandProperty Name"]
        elif sys.platform == "darwin":
            command = ["/usr/sbin/system_profiler", "SPDisplaysDataType"]
        else:
            command = ["lspci"]
        lines = subprocess.check_output(command, timeout=12, encoding="utf8", errors="replace",
                                        stderr=subprocess.DEVNULL).splitlines()
        return [s.strip() for s in lines if s.strip() and (os.name == "nt" or
                any(tag in s.lower() for tag in ("vga", "3d controller", "display controller", "chipset model")))]
    except (KeyError, OSError, subprocess.SubprocessError):
        return []


def inventory(project, workspace):
    paths = {}

    def collect(key, *candidates):
        found = paths.setdefault(key, [])
        for item in candidates:
            if item and Path(item).is_file() and str(item) not in found:
                found.append(str(item))

    def search(key, base, *patterns):
        for pattern in patterns:
            collect(key, *sorted(base.glob(pattern)))

    for name in ("blender", "godot", "godot4", "UnrealEditor", "unity", "ffmpeg", "ffprobe",
                 "obs64", "chrome", "msedge", "node", "npm", "pnpm", "git", "dotnet", "cmake",
                 "cargo", "rustc", "wasm-bindgen", "java", "adb", "nvidia-smi"):
        collect(name, shutil.which(name))
    collect("python", sys.executable)
    if os.name == "nt":
        pf = Path(os.environ.get("ProgramFiles", "C:/Program Files"))
        x86 = Path(os.environ.get("ProgramFiles(x86)", "C:/Program Files (x86)"))
        local = Path(os.environ.get("LOCALAPPDATA", Path.home() / "AppData/Local"))
        search("blender", pf, "Blender Foundation/Blender */blender.exe")
        search("UnrealEditor", pf, "Epic Games/UE_*/Engine/Binaries/Win64/UnrealEditor.exe")
        search("unity_editor", pf, "Unity/Hub/Editor/*/Editor/Unity.exe")
        search("godot", local, "Microsoft/WinGet/Packages/*Godot*/Godot*.exe")
        search("obs64", pf, "obs-studio/bin/64bit/obs64.exe")
        search("adb", local, "Android/Sdk/platform-tools/adb.exe")
        for root in (pf, x86, local):
            search("msedge", root, "Microsoft/Edge/Application/msedge.exe")
            search("chrome", root, "Google/Chrome/Application/chrome.exe")
        for root in (pf, x86):
            search("msbuild", root, "Microsoft Visual Studio/*/*/MSBuild/Current/Bin/MSBuild.exe")
            search("msvc", root, "Microsoft Visual Studio/*/*/VC/Tools/MSVC/*/bin/Hostx64/x64/cl.exe")
        search("windows_sdk", x86, "Windows Kits/10/bin/*/x64/rc.exe")
        for editor in paths["UnrealEditor"]:
            collect("RunUAT", Path(editor).parents[2] / "Build/BatchFiles/RunUAT.bat")
    elif sys.platform == "darwin":
        apps = Path("/Applications")
        search("blender", apps, "Blender*.app/Contents/MacOS/Blender")
        search("unity_editor", apps, "Unity/Hub/Editor/*/Unity.app/Contents/MacOS/Unity")
        search("godot", apps, "Godot*.app/Contents/MacOS/Godot")
    for base, prefix in ((project, ""), (workspace, "*/")):
        if base:
            search("local_godot", base, prefix + ".tools/godot/Godot*.exe",
                   prefix + ".tools/godot/Godot*linux*")
            search("local_adb", base, prefix + ".tools/android-sdk/platform-tools/adb.exe",
                   prefix + ".tools/android-sdk/platform-tools/adb")
    markers = [str(f.relative_to(project)) for name in
               ("*.uproject", "project.godot", "ProjectSettings/ProjectVersion.txt",
                "package.json", "package-lock.json", "npm-shrinkwrap.json", "pnpm-lock.yaml",
                "yarn.lock", "bun.lock", "bun.lockb", "Cargo.toml", "Cargo.lock",
                "export_presets.cfg", "CMakeLists.txt")
               for f in sorted(project.glob(name)) if f.is_file()]
    return dict(platform=platform.platform(), project=str(project), project_markers=markers,
                gpu_candidates=gpu_names(), tools=paths, **package_inventory(project))


def directory(value):
    path = Path(value).expanduser().resolve()
    if not path.is_dir():
        raise argparse.ArgumentTypeError(f"Not a directory: {value}")
    return path


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--project", type=directory, default=Path.cwd(),
                        help="Active engine or package root (default: current directory)")
    parser.add_argument("--workspace", type=directory,
                        help="Also check direct child projects for .tools Godot and Android binaries")
    args = parser.parse_args()
    print(json.dumps(inventory(args.project, args.workspace), indent=2))
