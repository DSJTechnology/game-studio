# Engine and target preflight

Preserve the project's active engine and locked versions. Check the real launch command, build manifest and deployment root. A repository can contain multiple historical runtimes, generated outputs or an incomplete migration. Use read-only preflight to choose a viable target. Defer scaffolding, new build probes and implementation until the [player-view concept](concept-art.md) has been saved and inspected.

## Inspect the machine

```powershell
$studio = Join-Path $HOME '.codex/skills/game-studio'
python "$studio/scripts/inspect_environment.py" --project "$PWD"
```

The script prints JSON to stdout. Add `--workspace "$HOME/workspace"` to look for project-local Godot and Android tools one level down. It checks PATH, familiar install locations, active project markers, selected installed JavaScript packages and OS graphics adapters. No editor or project code is launched. Empty results mean undetected. Check the project bootstrap, alternate install drives and version pins before ruling out an engine. A Unity CLI shim and the Unity editor are different entries. Do not repurpose another project's private configuration, credentials or signing material.

## Choose a new project's engine

Use explicit user constraints first. Among viable options choose the lowest integration risk that meets visual and delivery needs. Pick one primary runtime. For browser games, use the [browser engine and library checks](browser-games.md) to decide what to add before installing dependencies.

| Game | Default | Prove early |
|---|---|---|
| High-fidelity Windows 3D | Unreal | Editor and matching automation tools, compatible compiler and SDK where needed, content cooking, default map, packaged launch and shader startup. |
| Stylized cross-platform 3D | Unity for demanding skeletal animation or an established C# pipeline, Godot for compact scenes with a simpler export path | Correct editor, modules, activation where required, materials, controller, imported animation and build target. |
| Browser 3D | Three.js with a local bundler | Real GPU renderer, input capture, glTF materials, loading, audio unlock and production bundle via localhost. |
| 2D or illustrated | Godot for native, Phaser for web | Sprite scale and atlas import, font rendering, input, export templates or browser build. |
| Rust project or a brief that calls for Rust ECS | [Bevy](https://github.com/bevyengine/bevy) | Check the project's Rust toolchain, Cargo lockfile and target features. Prove a release build with real asset paths and input on the target. |
| Existing custom engine | Existing tools | Round-trip a representative asset. Explicitly check for stripped UVs, materials, animation and pivot transforms. |

Run a minimal build and launch on the intended target before investing in an unproven engine path. Prefer a project-local toolchain. If a new project's default cannot build locally, choose a feasible alternative consistent with the brief. Do not silently migrate an existing project or change the requested platform.

## Budget against the player device

- Specify hardware class, resolution, frame-rate target, memory and loading expectations. For responsive desktop games start at 60 fps (16.7 ms per frame). Check lower tiers independently. Record actual renderer, adapter and device. A strong development GPU does not establish phone performance.
- Measure a representative route, then assign asset budgets based on simultaneous visible objects, shadow passes, shader complexity, draw calls and texture residency. Reserve room for peak effects and spawning. Count decoded textures and mipmaps in memory.
- Native builds must launch outside the editor with their required runtime files. Web games need a working production server command, portable paths and resilient loading. Check touch, screen rotation where supported, safe areas, interruptions and resume on mobile. Clearly label emulation.
- Keep builds local by default. Check whether pushes trigger live publishing before any authorized repository operation.

For a physical phone, the desktop's loopback address points to the phone itself when entered there. Prefer an existing approved device tunnel. For an already authorized Android test device, a reverse port mapping can connect a phone browser to the desktop's local production server. Check existing mappings, avoid replacing them and remove only mappings you created. For authorized LAN testing, serve only the build folder on the selected private interface and use its reachable host address. Verify the URL from the phone and check secure-context limitations. Do not open firewall ports or deploy a public tunnel as a silent workaround. If only emulation works, report that distinction.
