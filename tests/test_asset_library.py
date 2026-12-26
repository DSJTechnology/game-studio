"""Exercise the local asset CLI only inside disposable directories."""
import hashlib
import json
import os
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

SCRIPT = Path(__file__).resolve().parents[1] / "scripts" / "asset_library.py"


class AssetLibraryTests(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.work = Path(tmp.name)
        self.home = self.work / "codex home"
        self.root = self.home / "game-studio-library"
        self.source = self.work / "props"
        self.model = self.source / "bell.blend"
        self.texture = self.source / "maps" / "brass.png"
        self.texture.parent.mkdir(parents=True)
        self.model.write_bytes(b"editable")
        self.texture.write_bytes(b"original")
        (self.source / "unlisted.txt").write_bytes(b"other")
        self.info = ["--credit", "Example studio", "--license", "Own work, private",
                     "--provenance", "Example project", "--tag", "prop", "--tag", "metal"]
        self.add = ["add", "bell", self.model, "--include", self.texture, *self.info, "--allow-copy"]

    def cli(self, *args, ok=True):
        result = subprocess.run([sys.executable, "-B", SCRIPT, *args], cwd=self.work,
                                env=dict(os.environ, CODEX_HOME=str(self.home), PYTHONUTF8="1"),
                                text=True, capture_output=True, encoding="utf8")
        self.assertEqual(result.returncode, 0 if ok else 2, result.stdout + result.stderr)
        self.assertNotIn("Traceback", result.stderr)
        return result.stdout.strip() if ok else result.stderr

    def test_unicode_fork_with_legacy_pipe(self):
        self.cli(*self.add, "--notes", "試験工房")
        dest = self.work / "工房"
        for cmd in (["search"], ["show", "bell@1"], ["fork", "bell@1", dest]):
            result = subprocess.run([sys.executable, "-B", SCRIPT, *cmd], cwd=self.work,
                                    env=dict(os.environ, CODEX_HOME=str(self.home), PYTHONIOENCODING="cp1252"),
                                    capture_output=True, check=True)
            self.assertIn("工房", result.stdout.decode("utf8"))
        self.assertTrue((dest / "bell.blend").is_file())

    def test_record_search_fork_and_branch(self):
        self.assertEqual(self.cli(*self.add, "--notes", "check patina"), "bell@1")
        entry = json.loads(self.cli("show", "bell@1"))
        self.assertIsNone(entry["parent"])
        self.assertEqual(entry["license"], "Own work, private")
        self.assertEqual(entry["source"], "bell.blend")
        self.assertEqual(entry["files"][1]["sha256"], hashlib.sha256(b"original").hexdigest())
        self.assertIn("bell@1\tcandidate\tmetal, prop", self.cli("search", "PATINA", "--tag", "prop"))
        self.assertFalse(self.cli("search", "--status", "approved"))
        self.assertFalse(self.cli("search", "--tag", "missing"))
        self.texture.write_bytes(b"edited")
        dest = self.work / "edit one"
        self.cli("fork", "bell@1", dest)
        self.assertEqual((dest / "maps/brass.png").read_bytes(), b"original")
        self.assertFalse((dest / "unlisted.txt").exists())
        self.cli("fork", "bell@1", dest, ok=False)
        self.assertEqual((dest / "bell.blend").read_bytes(), b"editable")
        self.assertEqual(self.cli(*self.add, "--status", "revise"), "bell@2")
        self.assertEqual(json.loads(self.cli("show", "bell@2"))["parent"], "bell@1")
        self.assertEqual(self.cli(*self.add, "--parent", "bell@1", "--status", "approved"), "bell@3")
        self.assertEqual(json.loads(self.cli("show", "bell@3"))["parent"], "bell@1")
        self.assertIn("Verified 3", self.cli("verify"))

    def test_private_reference_is_not_a_copy(self):
        spec = ["add", "guide", self.model, *self.info, "--status", "reference"]
        self.cli(*spec, "--allow-copy", ok=False)
        self.cli(*spec)
        self.assertFalse((self.root / "guide@1/files").exists())
        self.cli("verify", "guide@1")
        dest = self.work / "forbidden"
        self.cli("fork", "guide@1", dest, ok=False)
        self.assertFalse(dest.exists())
        self.cli(*self.add, "--parent", "guide@1", ok=False)
        self.model.write_bytes(b"modified")
        self.assertIn("file changed", self.cli("verify", ok=False))
        self.model.unlink()
        self.cli("verify", ok=False)

    def test_reject_invalid_or_missing_inputs(self):
        self.cli("add", "bell", self.model, *self.info, ok=False)
        self.cli("add", "../bell", self.model, *self.info, "--allow-copy", ok=False)
        self.cli("add", "bell", self.model, *self.info, "--allow-copy", "--base", self.texture.parent, ok=False)
        self.cli(*self.add, "--include", self.model, ok=False)
        self.cli(*self.add, "--parent", "missing@1", ok=False)
        self.cli(*self.add, "--include", self.source / "missing", ok=False)
        self.assertFalse((self.root / "bell@1").exists())
        self.cli(*self.add)
        self.cli("fork", "bell@1", self.root / "edit", ok=False)
        self.cli("show", "../bell@1", ok=False)
        self.cli("show", "bell@0", ok=False)
        self.cli("show", "bell@01", ok=False)

    def test_corruption_cannot_reach_workspace(self):
        root = self.work / "custom"
        self.cli("--root", root, *self.add)
        self.assertFalse(self.root.exists())
        rev = root / "bell@1"
        dest = self.work / "edit"
        (rev / "files/maps/brass.png").write_bytes(b"tampered")
        self.cli("--root", root, "verify", ok=False)
        self.cli("--root", root, "fork", "bell@1", dest, ok=False)
        self.assertFalse(dest.exists())
        (rev / "files/maps/brass.png").write_bytes(b"original")
        (rev / "files/extra").write_bytes(b"extra")
        self.cli("--root", root, "verify", ok=False)
        (rev / "files/extra").unlink()
        self.cli("--root", root, "verify")
        manifest = next(rev.glob("manifest-*.json"))
        manifest.write_bytes(manifest.read_bytes().replace(b"candidate", b"approved"))
        self.assertIn("manifest changed", self.cli("--root", root, "show", "bell@1", ok=False))

    def test_manifest_paths_checked_even_after_rehash(self):
        self.cli(*self.add)
        manifest = next((self.root / "bell@1").glob("manifest-*.json"))
        original = json.loads(manifest.read_bytes())
        for unsafe in ("../outside", "foo/../bar", "D:/outside", "/absolute", "foo\\..\\bar", "file:stream"):
            original["source"] = original["files"][0]["path"] = unsafe
            raw = json.dumps(original).encode()
            manifest.unlink()
            manifest = manifest.with_name(f"manifest-{hashlib.sha256(raw).hexdigest()}.json")
            manifest.write_bytes(raw)
            self.cli("fork", "bell@1", self.work / "edit", ok=False)
            self.assertFalse((self.work / "edit").exists())


if __name__ == "__main__":
    unittest.main()
