"""Exercise the optional armed hero evidence without recording a game."""

import json
import os
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest
from unittest.mock import patch

SCRIPTS = Path(__file__).resolve().parents[1] / "scripts"
sys.path.insert(0, str(SCRIPTS))
import review_cycles as review


class HumanReviewTests(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.path = Path(tmp.name).resolve() / "log.json"
        (self.path.parent / "take.mp4").write_bytes(b"mocked video")
        frames = [n / 10 for n in range(300)]
        probe = patch("clip_check.inspect_clip", return_value={
            "times": frames, "changes": list(range(len(frames))), "sound": True, "end": 30})
        probe.start()
        self.addCleanup(probe.stop)

    def check_scenes(self, log):
        # Main log, interface and cycle evidence are intentionally left blank.
        self.path.write_text(json.dumps(log), encoding="utf8")
        html, problems = review.check(log, self.path)
        return html["PRODUCTION"], [p for p in problems if p.startswith("Scene ") or "hero" in p]

    def filled(self):
        log = review.blank(armed_hero=True)
        log["production"]["hero_actor"] = "Player One"
        for n, (key, row) in enumerate(log["production"]["scenes"].items()):
            row.update(clip="take.mp4", at=n, through=n + 1, seen=key, heard="footsteps",
                       verified=True, control=f"input for {key}")
            if "actor" in row:
                row["actor"] = "Player One"
            for name in review.OUTCOMES.get(key, {}):
                row[name] = f"{key} {name} observed"
        return log

    def test_non_latin_output_path(self):
        path = self.path.parent / "工房" / "log.json"
        result = subprocess.run([sys.executable, "-B", SCRIPTS / "review_cycles.py", path, "--init"],
                                env=dict(os.environ, PYTHONIOENCODING="cp1252"),
                                capture_output=True, check=True)
        self.assertIn("工房", result.stdout.decode("utf8"))
        self.assertTrue(path.is_file())

    def test_party_and_armed_cli(self):
        command = [sys.executable, "-B", str(SCRIPTS / "review_cycles.py"), str(self.path)]
        subprocess.run([*command, "--init", "--party-rpg", "--armed-hero", "--scene", "impact"],
                       check=True, capture_output=True)
        production = json.loads(self.path.read_text(encoding="utf8"))["production"]
        self.assertEqual(production["profile"], "party-rpg")
        self.assertIs(production["armed_hero"], True)
        for key in (*review.PARTY_SCENES, *review.HERO_SCENES, "impact"):
            self.assertIn(key, production["required"])
            self.assertIn(key, production["scenes"])
        self.assertEqual(subprocess.run([*command, "--armed-hero"], capture_output=True).returncode, 2)

    def test_review_reports_controls_actor_and_recovery(self):
        html, issues = self.check_scenes(self.filled())
        self.assertEqual(issues, [])
        self.assertEqual(html.count("Playable actor</b> · Player One"), 6)
        for key in review.HERO_SCENES:
            self.assertIn(f"input for {key}", html)
        self.assertIn("hero_hurt damage observed", html)
        self.assertIn("hero_hurt recovery observed", html)

    def test_cannot_remove_damage_scene(self):
        log = self.filled()
        production = log["production"]
        production["required"].remove("hero_hurt")
        del production["scenes"]["hero_hurt"]
        self.assertIn("Scene hero_hurt is missing", self.check_scenes(log)[1])

    def test_wrong_actor_and_incomplete_observations(self):
        log = self.filled()
        rows = log["production"]["scenes"]
        rows["hero_hurt"].update(actor="Opponent", damage=[], recovery=" ")
        del rows["hero_walk"]["control"]
        rows["hero_jog"] = None
        _, problems = self.check_scenes(log)
        for issue in ("Scene hero_hurt actor must match production.hero_actor",
                      "Scene hero_hurt needs damage", "Scene hero_hurt needs recovery",
                      "Scene hero_walk needs control", "Scene hero_jog is missing"):
            self.assertIn(issue, problems)

    def test_disallow_overlapping_evidence(self):
        log = self.filled()
        rows = log["production"]["scenes"]
        rows["hero_jog"]["at"] = rows["hero_walk"]["at"] + 0.5
        self.assertIn("does not overlap hero_walk", self.check_scenes(log)[1][0])

    def test_explicit_false_without_hero_scenes(self):
        general = review.blank()
        general["production"]["armed_hero"] = False
        html, issues = self.check_scenes(general)
        self.assertNotIn("Armed hero", html)
        self.assertFalse(any("hero" in s for s in issues))
        marked = self.filled()
        marked["production"]["armed_hero"] = False
        self.assertTrue(any("armed_hero" in issue for issue in self.check_scenes(marked)[1]))

    def test_old_logs_do_not_require_hero(self):
        for version in (1, 2, 3, 4):
            log = review.blank(party_rpg=version == 4)
            log["version"] = version
            self.assertNotIn("armed_hero", log["production"])
            html, issues = self.check_scenes(log)
            self.assertNotIn("Armed hero", html)
            self.assertFalse(any("hero" in s for s in issues))
