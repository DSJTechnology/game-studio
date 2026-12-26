"""Install Game Studio and its six specialists as sibling Codex skills."""

import argparse
import os
from pathlib import Path
import stat
import tempfile
import zipfile

ROOT = Path(__file__).resolve().parent
SUITE_VERSION = (ROOT / "VERSION").read_text(encoding="utf-8").strip()
ROLES = ("characters", "animation", "story", "combat", "environments", "audio")


def sources():
    """Ship only skill resources, never the checkout, prompts or project artifacts."""
    for name in ("game-studio", *("game-" + role for role in ROLES)):
        folder = ROOT if name == "game-studio" else ROOT / "specialists" / name
        entry = folder / "SKILL.md"
        if f"name: {name}" not in entry.read_text(encoding="utf-8").splitlines():
            raise ValueError(f"Unexpected skill name in {entry}")
        files = [entry, folder / "agents/openai.yaml"]
        for pattern in ("references/*.md", "scripts/*.py", "assets/*.py", "assets/*.html"):
            files.extend(sorted(folder.glob(pattern)))
        for src in files:
            rel = src.relative_to(folder)
            if not src.is_file() or src.resolve() != src:
                raise ValueError(f"Missing or linked resource {src}")
            yield Path(name) / rel, src
        yield Path(name) / "VERSION", ROOT / "VERSION"


def preflight(dest, update):
    changes = []
    for rel, src in sources():
        root = dest / rel.parts[0]
        if root == ROOT:
            # Earlier versions recommended cloning directly into the skills folder.
            continue
        target = dest / rel
        for path in (root, target.parent, target):
            if path.is_symlink() or (path.exists() and (
                getattr(path.stat(follow_symlinks=False), "st_file_attributes", 0)
                & stat.FILE_ATTRIBUTE_REPARSE_POINT
            )):
                raise ValueError(f"Refusing to update a linked path {path}")
        if root.exists():
            if (root / ".git").exists():
                raise ValueError(f"Update the checkout in {root} with git and run its installer")
            entry = root / "SKILL.md"
            if entry.is_symlink() or not entry.is_file() or (
                f"name: {root.name}" not in entry.read_text(encoding="utf-8").splitlines()
            ):
                raise ValueError(f"Different or incomplete skill already present at {root}")
        if target.parent.exists() and not target.parent.is_dir():
            raise ValueError(f"Expected directory {target.parent}")
        if target.exists():
            if target.read_bytes() == src.read_bytes():
                continue
            if not update:
                raise ValueError(f"{target} differs. Review your edits before using --update")
        changes.append((rel, src))
    return changes


def install(dest, update=False, dry_run=False):
    dest = dest.expanduser().resolve()
    changes = preflight(dest, update)
    if not changes:
        print(f"Game Studio {SUITE_VERSION} is up to date in {dest}")
        return
    for rel, _ in changes:
        print("Update" if (dest / rel).exists() else "Add", rel)
    if dry_run:
        return
    dest.mkdir(parents=True, exist_ok=True)
    previous = [rel for rel, _ in changes if (dest / rel).exists()]
    if previous:
        with tempfile.NamedTemporaryFile(dir=dest, prefix=".game-studio-backup-",
                                         suffix=".zip", delete=False) as backup:
            with zipfile.ZipFile(backup, "w", zipfile.ZIP_DEFLATED) as archive:
                for rel in previous:
                    archive.write(dest / rel, rel.as_posix())
        print(f"Previous files saved in {backup.name}")
    for rel, src in changes:
        target = dest / rel
        target.parent.mkdir(parents=True, exist_ok=True)
        with tempfile.NamedTemporaryFile(dir=target.parent, delete=False) as temp:
            temp.write(src.read_bytes())
        Path(temp.name).replace(target)
    print(f"Installed Game Studio {SUITE_VERSION} and six specialists in {dest}. Restart Codex to refresh discovery.")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--version", action="version", version=f"Game Studio {SUITE_VERSION}")
    home = Path(os.environ.get("CODEX_HOME") or Path.home() / ".codex")
    parser.add_argument("--skills-dir", type=Path, default=home / "skills",
                        help="Destination skills directory, defaults to CODEX_HOME/skills")
    parser.add_argument("--update", action="store_true",
                        help="Back up and replace differing files in existing matching skills")
    parser.add_argument("--dry-run", action="store_true", help="Preview changes without writing")
    args = parser.parse_args()
    try:
        install(args.skills_dir, args.update, args.dry_run)
    except (OSError, ValueError) as exc:
        parser.error(str(exc))
