"""Index NVIDIA SimReady names, search offline, or fetch one pinned package."""

import argparse
import hashlib
from http.client import HTTPException
import json
import os
from pathlib import Path
import re
from tempfile import NamedTemporaryFile, TemporaryDirectory
from urllib.parse import quote, urlsplit
from urllib.request import HTTPRedirectHandler, build_opener


SOURCE = "https://huggingface.co/datasets/nvidia/simready-assets"
API = "https://huggingface.co/api/datasets/nvidia/simready-assets"
NOTICE = {
    "source": SOURCE,
    "publisher": "NVIDIA",
    "license": "CC-BY-4.0",
    "license_url": "https://creativecommons.org/licenses/by/4.0/",
    "note": "Verify each package's license and notices before use. "
            "Credit the source, link the license and record changes.",
}
MANIFEST = "com.nvidia.simready.packaging.json"
LICENSE = ".metadata/LICENSE.txt"
ROOTS = ".metadata/com.nvidia.simready.root_usds.json"
BOM = ".metadata/com.nvidia.simready.packaging.bom.json"


class HubRedirect(HTTPRedirectHandler):
    """Allow only the Hub and its signed file delivery hosts."""
    def redirect_request(self, req, fp, code, msg, headers, newurl):
        u = urlsplit(newurl)
        if u.scheme != "https" or not re.fullmatch(r"huggingface\.co|[\w.-]+\.hf\.co", u.netloc):
            raise ValueError("Unexpected Hugging Face redirect")
        return super().redirect_request(req, fp, code, msg, headers, newurl)


urlopen = build_opener(HubRedirect()).open


def page(url):
    with urlopen(url, timeout=30) as response:
        links = response.headers.get("Link", "")
        nxt = re.search(r'<([^>]+)>;\s*rel="next"', links)
        if links and not nxt:
            raise ValueError("Unrecognized SimReady pagination")
        raw = response.read(4_000_001)
        if len(raw) > 4_000_000:
            raise ValueError("Oversized SimReady API response")
        return json.loads(raw), nxt[1] if nxt else None


def entries(tree, query=""):
    url, visited = tree + query, set()
    while url:
        if url in visited or len(visited) >= 64 or url.split("?", 1)[0] != tree:
            raise ValueError("Invalid SimReady pagination link")
        visited.add(url)
        rows, url = page(url)
        if not rows or not isinstance(rows, list):
            raise ValueError("Incomplete SimReady listing")
        yield from rows


def index(path):
    info, _ = page(API + "?expand=sha&expand=cardData")
    sha = info["sha"]
    if not re.fullmatch("[0-9a-f]{40}", sha) or info["cardData"]["license"] != "cc-by-4.0":
        raise ValueError("Unexpected SimReady revision or license. Review the dataset card.")
    names = {r["path"] for r in entries(API + "/tree/" + sha) if r["type"] == "directory"}
    data = {**NOTICE, "revision": sha, "count": len(names), "paths": sorted(names)}
    validate(data)
    # Publish a complete snapshot only after the last page succeeds.
    path.parent.mkdir(parents=True, exist_ok=True)
    with NamedTemporaryFile(dir=path.parent, delete=False) as temp:
        pending = Path(temp.name)
    try:
        pending.write_text(json.dumps(data, indent=2) + "\n", encoding="utf-8")
        pending.replace(path)
    finally:
        pending.unlink(missing_ok=True)
    return {**NOTICE, "revision": sha, "count": len(names), "index": str(path)}


def validate(data):
    names = data["paths"]
    if (not isinstance(names, list) or not names or data["count"] != len(names)
            or not re.fullmatch("[0-9a-f]{40}", data["revision"])
            or data["source"] != SOURCE or data["license"] != NOTICE["license"]
            or any(not re.fullmatch("[A-Za-z0-9][A-Za-z0-9_.-]*", n) for n in names)):
        raise ValueError("Invalid SimReady metadata cache. Run 'simready.py index' to refresh.")


def cached(path):
    if not path.is_file():
        raise ValueError("No local SimReady metadata. Run 'simready.py index' first.")
    data = json.loads(path.read_text(encoding="utf-8"))
    validate(data)
    return data


def search(path, terms, limit):
    data = cached(path)
    words = re.findall("[a-z0-9]+", " ".join(terms).lower())
    if not words or limit < 1:
        raise ValueError("Search needs keywords and a positive result limit.")
    hits = [n for n in data["paths"] if all(w in n.lower() for w in words)]
    sha = data["revision"]
    return {**NOTICE, "revision": sha, "count": len(data["paths"]), "matches": len(hits),
            "results": [{"path": n, "url": f"{SOURCE}/tree/{sha}/{n}"} for n in hits[:limit]]}


def safe_component(part):
    return (re.fullmatch(r"[A-Za-z0-9_.@()+ -]+", part) and not part.endswith((".", " "))
            and not re.fullmatch(r"CON|PRN|AUX|NUL|COM\d|LPT\d", part.partition(".")[0].strip(), re.I))


def package_files(sha, name, max_mb):
    files, seen, total = {}, set(), 0
    for item in entries(f"{API}/tree/{sha}/{name}", "?recursive=true"):
        folder, _, key = item["path"].partition("/")
        if (folder != name or key.casefold() in seen or item["type"] not in ("file", "directory")
                or not all(safe_component(part) for part in key.split("/"))):
            raise ValueError("Invalid or duplicate package path")
        seen.add(key.casefold())
        if item["type"] == "file":
            size = item["size"]
            if type(size) is not int or size < 0:
                raise ValueError("Invalid file size")
            total += size
            if total > max_mb * 1_000_000:
                raise ValueError(f"Package exceeds {max_mb} MB. No package files fetched.")
            files[key] = item
    for key in (MANIFEST, LICENSE, ROOTS, BOM):
        if key not in files or not 0 < files[key]["size"] <= 4_000_000:
            raise ValueError(f"Missing or invalid package metadata: {key}")
    return files, total


def transfer(base, stage, key, item):
    dest = stage / key
    dest.parent.mkdir(parents=True, exist_ok=True)
    remaining, digest = item["size"], hashlib.sha256()
    with urlopen(base + quote(key), timeout=45) as response, dest.open("xb") as out:
        while remaining:
            block = response.read(min(remaining, 256 * 1024))
            if not block:
                raise ValueError(f"Incomplete download: {key}")
            digest.update(block)
            out.write(block)
            remaining -= len(block)
        if response.read(1):
            raise ValueError(f"Unexpected additional data: {key}")
    if "lfs" in item and digest.hexdigest() != item["lfs"]["oid"]:
        raise ValueError(f"LFS checksum mismatch: {key}")
    return digest.hexdigest()


def fetch(path, name, dest, max_mb):
    data = cached(path)
    if name not in data["paths"] or not 1 <= max_mb <= 1024:
        raise ValueError("Use an exact cached asset name and a limit of 1–1024 MB.")
    if os.path.lexists(dest):
        raise ValueError("Choose a new destination folder.")
    sha = data["revision"]
    files, total = package_files(sha, name, max_mb)
    base = f"{SOURCE}/resolve/{sha}/{name}/"
    dest.parent.mkdir(parents=True, exist_ok=True)
    with TemporaryDirectory(prefix=".simready-", dir=dest.parent) as tmp:
        stage = Path(tmp) / "package"
        transfer(base, stage, MANIFEST, files[MANIFEST])
        manifest = json.loads((stage / MANIFEST).read_bytes())
        if manifest["license"] != NOTICE["license"]:
            raise ValueError("Package license does not match CC-BY-4.0")
        for key in (LICENSE, ROOTS, BOM):
            transfer(base, stage, key, files[key])
        roots = json.loads((stage / ROOTS).read_bytes())["entries"]
        if (not (stage / LICENSE).read_bytes().strip() or not isinstance(roots, list) or not roots
                or any(r not in files or not r.lower().endswith((".usd", ".usda", ".usdc")) for r in roots)):
            raise ValueError("Missing license text or root USD files")
        expected = {}
        for entry in json.loads((stage / BOM).read_bytes())["items"]:
            key = entry["relative_path"]
            if key not in files or entry["size"] != files[key]["size"]:
                raise ValueError("Incomplete package listing against bill of materials")
            expected[key] = entry["hash"]["sha256"]
        if any(r not in expected for r in roots):
            raise ValueError("Unlisted root USD in bill of materials")
        for key, item in files.items():
            if key not in (MANIFEST, LICENSE, ROOTS, BOM):
                checksum = transfer(base, stage, key, item)
                if key in expected and checksum != expected[key]:
                    raise ValueError(f"Package checksum mismatch: {key}")
        if os.path.lexists(dest):
            raise ValueError("Destination appeared during download.")
        stage.rename(dest)
    return {**NOTICE, "revision": sha, "url": f"{SOURCE}/tree/{sha}/{name}",
            "path": str(dest), "root_usds": roots, "files": len(files), "bytes": total}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    home = Path(os.environ.get("CODEX_HOME") or Path.home() / ".codex").expanduser()
    parser.add_argument("--root", type=Path, default=home / "game-studio-library")
    commands = parser.add_subparsers(dest="command", required=True)
    commands.add_parser("index", help="Refresh local metadata from Hugging Face. No models downloaded.")
    find = commands.add_parser("search", help="Search cached names by keyword in any order.")
    find.add_argument("terms", nargs="+")
    find.add_argument("--limit", type=int, default=10)
    pull = commands.add_parser("fetch", help="Download one exact cached name to a new folder.")
    pull.add_argument("name")
    pull.add_argument("destination", type=Path)
    pull.add_argument("--max-mb", type=int, default=128, help="Package size limit in MB (1–1024, default 128).")
    args = parser.parse_args()
    path = args.root.expanduser() / "simready.json"
    try:
        if args.command == "fetch":
            result = fetch(path, args.name, args.destination.expanduser(), args.max_mb)
        else:
            result = index(path) if args.command == "index" else search(path, args.terms, args.limit)
    except (OSError, ValueError, KeyError, TypeError, HTTPException) as exc:
        parser.error(f"Could not process SimReady request ({exc})")
    print(json.dumps(result, indent=2))


if __name__ == "__main__":
    main()
