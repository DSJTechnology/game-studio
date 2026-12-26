"""Exercise the public installer in disposable Codex homes."""

import json
import os
from pathlib import Path
import re
import shutil
import subprocess
import sys
import tempfile
import unittest
import zipfile

ROOT = Path(__file__).resolve().parents[1]
RELEASE = (ROOT / "VERSION").read_text(encoding="utf8").strip()
SKILLS = {"game-studio", "game-animation", "game-audio", "game-characters",
          "game-combat", "game-environments", "game-story"}


class SuiteTests(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.home = Path(tmp.name) / "codex home"
        self.dest = self.home / "skills"

    def install(self, *flags, source=ROOT, ok=True):
        result = subprocess.run([sys.executable, "-B", str(source / "install.py"), *flags],
                                cwd=self.home.parent, env=dict(os.environ, CODEX_HOME=str(self.home),
                                                              PYTHONUTF8="1"),
                                capture_output=True, text=True, encoding="utf-8")
        self.assertEqual(result.returncode, 0 if ok else 2, result.stdout + result.stderr)
        return result

    def check_layout(self, dest):
        self.assertEqual({f.parent.name for f in dest.glob("*/SKILL.md")}, SKILLS)
        studio = dest / "game-studio"
        lead = (studio / "SKILL.md").read_text(encoding="utf8")
        for role in SKILLS:
            folder = dest / role
            self.assertEqual((folder / "VERSION").read_text(encoding="utf8").strip(), RELEASE)
            entry = (folder / "SKILL.md").read_text(encoding="utf8")
            self.assertIn(f"name: {role}", entry.split("---", 2)[1].splitlines())
            ui = (folder / "agents/openai.yaml").read_text(encoding="utf8")
            self.assertIn(f"${role}", ui)
            self.assertIn("allow_implicit_invocation: true", ui)
            if role != "game-studio":
                self.assertIn(f"${role}", lead)
            for path in re.findall(r"`((?:references|scripts|assets)/[\w./-]+)`", entry):
                self.assertTrue((studio / path).is_file(), path)
        for doc in studio.rglob("*.md"):
            for url in re.findall(r"\]\((?!https?://)([^)]+)\)", doc.read_text(encoding="utf8")):
                self.assertTrue((doc.parent / url.split("#")[0]).is_file(), (doc.name, url))

    def test_release_version(self):
        self.assertRegex(RELEASE, r"^v\d+\.\d+\.\d+(?:-(?:alpha|beta|rc)\.\d+)?$")
        self.assertEqual(self.install("--version").stdout.strip(), f"Game Studio {RELEASE}")
        self.assertFalse(self.dest.exists())
        self.assertIn(f"## {RELEASE} ", (ROOT / "CHANGELOG.md").read_text(encoding="utf8"))

    def test_reviews_preserve_starting_version(self):
        self.install()
        studio = self.dest / "game-studio"
        log = self.home / "trial.json"
        cmd = [sys.executable, "-B", str(studio / "scripts/review_cycles.py"), str(log)]
        subprocess.run([*cmd, "--init"], check=True, capture_output=True)
        record = json.loads(log.read_text(encoding="utf8"))
        self.assertEqual(record["studio_version"], RELEASE)
        self.assertIsInstance(record["version"], int)
        (studio / "VERSION").write_text("v99.0.0", encoding="utf8")
        for report in ("trial.html", "legacy.html"):
            if report == "legacy.html":
                del record["studio_version"]
                log.write_text(json.dumps(record), encoding="utf8")
            result = subprocess.run([*cmd, "--report", report], capture_output=True)
            self.assertEqual(result.returncode, 1)  # Empty evidence is incomplete.
            html = (self.home / report).read_text(encoding="utf8")
            self.assertNotIn("v99.0.0", html)
            self.assertEqual(RELEASE in html, report == "trial.html")

    def test_clean_install_and_repeat(self):
        self.install("--dry-run")
        self.assertFalse(self.dest.exists())
        self.install()
        self.check_layout(self.dest)
        self.assertEqual(len(list(self.dest.rglob("SKILL.md"))), len(SKILLS))
        self.assertFalse((self.dest / "game-studio" / "prompts").exists())
        self.assertFalse((self.dest / "game-studio" / ".git").exists())
        self.install()
        self.assertFalse(list(self.dest.glob("*.zip")))

    def test_collision_stops_before_writing_other_skills(self):
        collision = self.dest / "game-audio"
        collision.mkdir(parents=True)
        entry = collision / "SKILL.md"
        entry.write_text("Unrelated project", encoding="utf8")
        self.install("--update", ok=False)
        self.assertEqual(list(self.dest.iterdir()), [collision])
        self.assertEqual(entry.read_text(encoding="utf8"), "Unrelated project")

    def test_update_protects_local_changes(self):
        self.install()
        path = self.dest / "game-story" / "SKILL.md"
        initial = path.read_bytes()
        changed = initial + b"\nLocal edits\n"
        path.write_bytes(changed)
        extra = path.with_name("local-notes.txt")
        extra.write_bytes(b"keep me")
        self.install(ok=False)
        self.install("--update", "--dry-run")
        self.assertEqual(path.read_bytes(), changed)
        self.assertFalse(list(self.dest.glob("*.zip")))
        self.install("--update")
        self.assertEqual(path.read_bytes(), initial)
        self.assertEqual(extra.read_bytes(), b"keep me")
        backup, = self.dest.glob("*.zip")
        with zipfile.ZipFile(backup) as archive:
            self.assertEqual(archive.read("game-story/SKILL.md"), changed)

    def test_custom_directory_and_git_protection(self):
        alt = self.home.parent / "custom skills"
        self.install("--skills-dir", str(alt))
        self.check_layout(alt)
        self.assertFalse(self.dest.exists())
        (alt / "game-story/.git").mkdir()
        self.install("--skills-dir", str(alt), "--update", ok=False)

    def test_previous_checkout_location(self):
        legacy = self.dest / "game-studio"
        for name in ("SKILL.md", "install.py", "VERSION"):
            legacy.mkdir(parents=True, exist_ok=True)
            shutil.copy2(ROOT / name, legacy / name)
        for name in ("agents", "assets", "references", "scripts", "specialists"):
            shutil.copytree(ROOT / name, legacy / name)
        (legacy / ".git").mkdir()
        self.install(source=legacy)
        self.check_layout(self.dest)
        self.assertTrue((legacy / ".git").is_dir())

    def test_linked_skill_is_never_overwritten(self):
        self.dest.mkdir(parents=True)
        try:
            (self.dest / "game-story").symlink_to(ROOT / "specialists/game-story",
                                                 target_is_directory=True)
        except OSError:
            self.skipTest("Directory symlink creation unavailable")
        self.install("--update", ok=False)
        self.assertFalse((self.dest / "game-studio").exists())
