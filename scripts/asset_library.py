"""Local asset revisions. Snapshots capture only the listed files, never a directory.

A revision is stored in SLUG@N with a checksummed manifest. These integrity
checks detect edits and stale files, not a malicious replacement of the whole
library. Keep a private backup. No license rights are inferred or granted.
"""
import argparse
import hashlib
import json
import os
from pathlib import Path, PurePosixPath
import re
import stat
import sys
import tempfile

STATUS = ("candidate", "revise", "approved", "reference")
SLUG = r"[a-z0-9]+(?:-[a-z0-9]+)*"
ID = re.compile(rf"({SLUG})@([1-9][0-9]*)")
DEVICE = re.compile(r"(?:aux|prn|nul|con|com[1-9¹²³]|lpt[1-9¹²³])(?:\..*)?", re.I)


def require(test, message):
    if not test:
        raise ValueError(message)


def identifier(value):
    match = ID.fullmatch(value)
    require(match, f"Expected a revision such as lantern@1, got {value!r}")
    return match[1], int(match[2])


def local(path):
    """Disallow symlink/junction redirection, including in parents."""
    path = path.expanduser().absolute()
    for part in (path, *path.parents):
        require(not part.is_symlink() and not (part.exists() and
                getattr(part.lstat(), "st_file_attributes", 0) & stat.FILE_ATTRIBUTE_REPARSE_POINT),
                f"Linked path: {part}")
    return path.resolve()


def relative(name):
    path = PurePosixPath(name)
    require(path.parts and path.as_posix() == name and not path.is_absolute(), f"Invalid path: {name}")
    for part in path.parts:
        require(part == part.rstrip(". ") and not re.search(r'[\\:<>|"?*\x00-\x1f]', part)
                and not DEVICE.fullmatch(part), f"Unsafe path: {name}")
    return path


def transfer(source, target=None):
    """Hash exactly the bytes read. A copy, when requested, is exclusive."""
    source = local(source)
    require(source.is_file(), f"Missing or non-regular file: {source}")
    before = source.stat()
    digest = hashlib.sha256()
    size = 0
    if target:
        target.parent.mkdir(parents=True, exist_ok=True)
    with source.open("rb") as inp:
        out = target.open("xb") if target else None
        try:
            while chunk := inp.read(1024 * 1024):
                digest.update(chunk)
                size += len(chunk)
                if out:
                    out.write(chunk)
        finally:
            if out:
                out.close()
    after = source.stat()
    require(size == before.st_size == after.st_size and before.st_mtime_ns == after.st_mtime_ns
            and before.st_ino == after.st_ino, f"Source changed during read: {source}")
    return {"sha256": digest.hexdigest(), "size": size}


def revisions(root):
    if not root.exists():
        return []
    return sorted((p.name for p in root.iterdir() if ID.fullmatch(p.name)), key=identifier)


def read(root, key):
    slug, version = identifier(key)
    folder = local(root / key)
    manifests = list(folder.glob("manifest-*.json"))
    require(len(manifests) == 1, f"{key}: missing or ambiguous manifest")
    manifest = local(manifests[0])
    raw = manifest.read_bytes()
    require(manifest.name == f"manifest-{hashlib.sha256(raw).hexdigest()}.json",
            f"{key}: manifest changed")
    data = json.loads(raw)
    require(data["id"] == key and data["slug"] == slug and data["version"] == version
            and data["status"] in STATUS, f"{key}: invalid identity or status")
    names = [relative(f["path"]).as_posix() for f in data["files"]]
    require(names and names[0] == data["source"] and len(set(n.casefold() for n in names)) == len(names),
            f"{key}: invalid or duplicate paths")
    if data["parent"]:
        identifier(data["parent"])
        require(data["parent"] != key and local(root / data["parent"]).is_dir(),
                f"{key}: missing or invalid parent")
    return data


def check(root, key, destination=None):
    data = read(root, key)
    ref = data["status"] == "reference"
    require(not ref or destination is None, f"{key}: references cannot be forked")
    directory = root / key / "files"
    if ref:
        require(not directory.exists(), f"{key}: a reference must not contain files")
        directory = local(Path(data["base"]))
    else:
        directory = local(directory)
        found = {p.relative_to(directory).as_posix() for p in directory.rglob("*") if not local(p).is_dir()}
        require(found == {f["path"] for f in data["files"]}, f"{key}: missing or unexpected files")
    for item in data["files"]:
        name = item["path"]
        info = transfer(directory / name, destination / name if destination else None)
        require(info == {"sha256": item["sha256"], "size": item["size"]},
                f"{key}: file changed: {name}")
    return data


def add(root, args):
    require(re.fullmatch(SLUG, args.slug), "Use lowercase letters, digits and single hyphens for the slug")
    ref = args.status == "reference"
    require(ref != args.allow_copy, "Use --allow-copy only for a cleared snapshot. Omit it for --status reference.")
    fields = {k: getattr(args, k).strip() for k in ("credit", "license", "provenance")}
    require(all(fields.values()), "Credit, license and provenance cannot be blank")
    previous = [key for key in revisions(root) if identifier(key)[0] == args.slug]
    version = identifier(previous[-1])[1] + 1 if previous else 1
    key = f"{args.slug}@{version}"
    parent = args.parent or (previous[-1] if previous else None)
    if parent:
        ancestor = check(root, parent)
        require(ref or ancestor["status"] != "reference", "A reference cannot supply a copied revision")
    files = [local(f) for f in (args.file, *args.include)]
    base = local(args.base) if args.base else files[0].parent
    names = []
    for path in files:
        require(root not in path.parents, f"Fork into a workspace before adding {path}")
        require(base in path.parents, f"File outside --base: {path}")
        names.append(relative(path.relative_to(base).as_posix()).as_posix())
    require(len(set(n.casefold() for n in names)) == len(names), "Duplicate asset file")
    record = dict(id=key, slug=args.slug, version=version, parent=parent, source=names[0],
                  base=str(base), status=args.status, tags=sorted(set(args.tag)), notes=args.notes,
                  files=[], **fields)
    root.mkdir(parents=True, exist_ok=True)
    with tempfile.TemporaryDirectory(dir=root) as tmp:
        folder = Path(tmp) / "revision"
        folder.mkdir()
        for path, name in zip(files, names):
            info = transfer(path, None if ref else folder / "files" / name)
            record["files"].append(dict(path=name, **info))
        raw = json.dumps(record, sort_keys=True, indent=2, ensure_ascii=False).encode("utf8")
        (folder / f"manifest-{hashlib.sha256(raw).hexdigest()}.json").write_bytes(raw)
        require(not (root / key).exists(), f"Revision exists: {key}")
        folder.rename(root / key)
    print(key)


def execute(args):
    root = local(args.root)
    if args.command == "add":
        add(root, args)
    elif args.command == "show":
        print(json.dumps(read(root, args.id), indent=2, ensure_ascii=False))
    elif args.command == "search":
        for key in revisions(root):
            data = read(root, key)
            if args.status and data["status"] != args.status:
                continue
            if not set(args.tag).issubset(data["tags"]):
                continue
            line = "\t".join([key, data["status"], ", ".join(data["tags"]), data["source"], data["notes"]])
            if args.query.casefold() in line.casefold():
                print(line)
    elif args.command == "verify":
        keys = [args.id] if args.id else revisions(root)
        for key in keys:
            check(root, key)
            print("OK", key)
        print(f"Verified {len(keys)} revision(s)")
    else:
        dest = local(args.dest)
        require(not dest.exists() and root not in (dest, *dest.parents),
                "Choose a new, nonexistent directory outside the library")
        dest.parent.mkdir(parents=True, exist_ok=True)
        with tempfile.TemporaryDirectory(dir=dest.parent) as tmp:
            stage = Path(tmp) / "fork"
            data = check(root, args.id, stage)
            stage.rename(dest)
        print(dest / data["source"])


def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    home = Path(os.environ.get("CODEX_HOME") or Path.home() / ".codex")
    parser.add_argument("--root", type=Path, default=home / "game-studio-library",
                        help="Private library directory (default: %(default)s)")
    cmd = parser.add_subparsers(dest="command", required=True)
    a = cmd.add_parser("add", help="Record a new revision, starting at slug@1",
                       description="Name every file explicitly. Relative file arguments use the working directory.")
    a.add_argument("slug", help="Stable name such as harbor-bell")
    a.add_argument("file", type=Path, help="Main editable file")
    a.add_argument("--base", type=Path, help="Preserve paths under this directory (default: main file's parent)")
    a.add_argument("--include", type=Path, action="append", default=[], help="Additional file, repeat as needed")
    a.add_argument("--parent", help="Derived from SLUG@N (defaults to the last revision of the same slug)")
    a.add_argument("--credit", required=True, help="Creator and credit text")
    a.add_argument("--license", required=True, help="Terms and permitted uses, or unknown for references")
    a.add_argument("--provenance", required=True, help="Source project, URL or evidence path")
    a.add_argument("--allow-copy", action="store_true", help="Confirm permission to copy and fork locally")
    a.add_argument("--notes", default="", help="Review findings and usage constraints")
    s = cmd.add_parser("search", help="List revision IDs, status, tags, main file and notes")
    s.add_argument("query", nargs="?", default="", help="Case-insensitive substring")
    for sub in (a, s):
        sub.add_argument("--tag", action="append", default=[], help="Tag, repeat as needed")
        sub.add_argument("--status", choices=STATUS, default="candidate" if sub is a else None,
                         help="References store paths and hashes only")
    show = cmd.add_parser("show", help="Read the local JSON manifest")
    show.add_argument("id", metavar="SLUG@N")
    fork = cmd.add_parser("fork", help="Verify and copy a snapshot to a new workspace")
    fork.add_argument("id", metavar="SLUG@N")
    fork.add_argument("dest", type=Path, help="New directory outside the library")
    verify = cmd.add_parser("verify", help="Check manifests, sidecars and hashes, including reference sources")
    verify.add_argument("id", metavar="SLUG@N", nargs="?", help="Omit to verify all")
    try:
        execute(parser.parse_args())
    except (OSError, ValueError, KeyError, TypeError, RuntimeError) as exc:
        parser.error(str(exc))


if __name__ == "__main__":
    # Redirected Windows output otherwise uses the active legacy code page.
    sys.stdout.reconfigure(encoding="utf-8")
    main()
