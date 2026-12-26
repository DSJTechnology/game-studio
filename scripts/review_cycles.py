"""Create a production log or check its evidence and write an offline HTML review.

python review_cycles.py review/log.json --init
python review_cycles.py review/rpg.json --init --party-rpg
python review_cycles.py review/action.json --init --armed-hero --scene impact --scene stealth
python review_cycles.py review/log.json --release --report review.html

A successful check covers record structure and linked files only. It cannot prove
that playtesting happened, that the images are genuine or that a game is good.
"""
import argparse
from bisect import bisect_left, bisect_right
from datetime import datetime, timezone
import hashlib
from html import escape
import json
import math
from pathlib import Path
import re
import shutil
import subprocess
import sys
from urllib.parse import quote

MINIMUM = 10
PASSES = (
    "Character design and anatomy", "Geometry, textures and materials",
    "Lighting, shadows and atmosphere", "Environment and world building",
    "Animation and movement", "Physics and collision", "Controls and combat",
    "Enemy behavior", "Interface and feedback", "Sound and immersion",
    "Balance and progression", "Performance", "Bugs and edge cases",
)
NOTES = {"benchmark": "Camera and visual targets", "baseline_build": "First playable",
         "milestones": "Milestone critiques", "release_test": "Packaged playtest",
         "remaining": "Limitations and unverified work"}
DETAILS = {"build": "Build", "playtest": "Playtest", "change": "Change",
           "comparison": "Comparison", "regression": "Regression check"}
INTERFACE_FRAMES = {"choice": "Chosen design", "alternative": "Alternative design",
                    "in_play": "In play", "secondary": "Another shipped state"}
IMAGES = {".png", ".jpg", ".jpeg", ".webp"}
PROOF = IMAGES | {".wav", ".mp3", ".ogg", ".mp4", ".webm", ".mov", ".json", ".txt", ".csv", ".log"}


VERSION = 4
LEGACY_SCENES = ("core", "pressure")
BASE_SCENES = ("core", "contrast", "everyday", "pressure")
PARTY_SCENES = ("character", "dialogue", "hub", "party", "loadout")
HERO_SCENES = ("hero_walk", "hero_jog", "hero_guard", "hero_hit", "hero_miss", "hero_hurt")
CONTROL_SCENES = (*BASE_SCENES, "impact", "stealth", *HERO_SCENES)
SCENES = (*CONTROL_SCENES, *PARTY_SCENES, "payoff")
FEEL = {"intent": "Intended experience", "comparison": "Player comparison",
        "world": "Everyday life and world response", "comfort": "Repeated use and comfort"}
SCENE_LABELS = {"core": "Signature action", "contrast": "Matched comparison",
                "everyday": "Everyday interaction", "pressure": "Under pressure",
                "impact": "Impact and recovery", "stealth": "Stealth and detection",
                "payoff": "Payoff and return", "loadout": "Equipment and bindings",
                "hero_walk": "Slow walk", "hero_jog": "Jog", "hero_guard": "Entering guard",
                "hero_hit": "Hero lands a strike", "hero_miss": "Hero misses",
                "hero_hurt": "Hero takes damage"}
OUTCOMES = {
    "everyday": {"interrupt_retry": "Interruption and retry"},
    "pressure": {"readability": "Cue understood before acting", "resolution": "Cause and consequence"},
    "payoff": {"reward": "What the player gained or changed", "follow_through": "Use and return"},
    "character": {"movement": "Whole-body motion", "reaction": "Contact and aftermath"},
    "dialogue": {"understanding": "Story in the player's words", "delivery": "Performance and continuity"},
    "hub": {"services": "Using a service and finding the way back"},
    "party": {"execution": "Who carried out the order", "autonomy": "What everyone else did"},
    "loadout": {"discover": "Unaided discovery", "change": "Change, cancel and use after reload"},
    "hero_walk": {"footwork": "Walking foot plants and weight transfer", "carry": "Travel grip and arm swing"},
    "hero_jog": {"footwork": "Jogging push-off and landing", "carry": "Weapon and shoulder motion at speed"},
    "hero_guard": {"transition": "Hero's change of weight and weapon position on entering guard"},
    "hero_hit": {"contact": "How the hero drives and checks the weapon", "recovery": "Rebalance after contact"},
    "hero_miss": {"follow_through": "Hero's momentum beyond the target", "recovery": "Regaining control after a miss"},
    "hero_hurt": {"damage": "Damage received and the hero's interrupted pose", "recovery": "Hero's return to control"},
}
VIDEO = {".mp4", ".webm", ".mov"}


def blank(scenes=(), party_rpg=False, armed_hero=False):
    profile = "party-rpg" if party_rpg else "general"
    required = list(dict.fromkeys([*BASE_SCENES, "payoff", *(PARTY_SCENES if party_rpg else ()),
                                   *(HERO_SCENES if armed_hero else ()), *scenes]))
    start = datetime.now(timezone.utc).isoformat(timespec="seconds")
    moments = {}
    for key in required:
        row = dict(clip="", at=None, through=None, seen="", heard="", verified=False)
        if key in CONTROL_SCENES:
            row["control"] = ""
        if key in HERO_SCENES:
            row["actor"] = ""
        row.update(dict.fromkeys(OUTCOMES.get(key, {}), ""))
        if key == "dialogue":
            row["unskipped"] = False
        moments[key] = row
    production = dict(work=[dict(start=start, end="", result="")], build="", player_test="",
                      critique="", retest="", early_review="", mix="live", silence_reason="",
                      feel={**dict.fromkeys(FEEL, ""), "verified": False},
                      profile=profile, required=required, scenes=moments)
    if armed_hero:
        production.update(armed_hero=True, hero_actor="")
    marker = Path(__file__).resolve().parents[1] / "VERSION"
    studio_version = marker.read_text(encoding="utf-8").strip() if marker.is_file() else None
    return dict(version=VERSION, studio_version=studio_version,
                game="", concept="", baseline="", final="", cycles=[],
                interface=dict.fromkeys((*INTERFACE_FRAMES, "decision", "review"), ""),
                production=production, passes=dict.fromkeys(PASSES, ""),
                **dict.fromkeys(NOTES, ""), next="")


def production_review(data, field, asset, link, digests, problems, version):
    """Validate logged work intervals and observations from the packaged game."""
    if not isinstance(data, dict):
        problems.append("Missing production review. Preserve existing cycles and add production fields.")
        return "<p>Production evidence pending.</p>"
    start_count = len(problems)
    items = []

    def line(label, value):
        items.append(f"<p><strong>{escape(label)}</strong><span>{escape(value or 'Pending')}</span></p>")

    seconds, last = 0, None
    work = data.get("work")
    if not isinstance(work, list) or not work:
        problems.append("Missing active work intervals")
        work = []
    for i, entry in enumerate(work, 1):
        tag = f"Work interval {i}"
        if not isinstance(entry, dict):
            raise ValueError(f"{tag} must be an object")
        result = field(entry, "result", tag)
        try:
            start, end = (datetime.fromisoformat(field(entry, k, tag).replace("Z", "+00:00"))
                          for k in ("start", "end"))
            if (start.tzinfo is None or end.tzinfo is None or end <= start or
                    (last and start < last) or end > datetime.now(timezone.utc)):
                raise ValueError
        except (ValueError, OverflowError):
            problems.append(f"{tag} needs ordered, non-overlapping past timestamps with time zones")
            continue
        last = end
        seconds += (end - start).total_seconds()
        line(tag, f"{start.isoformat()} → {end.isoformat()} · {result}")
    line("Logged active work", f"{int(seconds // 3600)} h {int(seconds // 60 % 60)} min")
    for key, label in (("build", "Packaged build"), ("player_test", "Player-facing test"),
                       ("critique", "Fresh critique"), ("retest", "Correction and replay")):
        line(label, field(data, key, "Production"))
    if seconds < 4 * 3600 or data.get("early_review"):
        line("Early finish review", field(data, "early_review", "Under four logged hours"))
    silent = data.get("mix") == "intentional-silence"
    if silent:
        line("Intentional silence", field(data, "silence_reason", "Production"))
    elif data.get("mix") != "live":
        problems.append("Verify the unaltered live game mix")
    review_feel = version >= 3 or "feel" in data
    if review_feel:
        feel = data.get("feel")
        if not isinstance(feel, dict):
            problems.append("Missing game feel review. Restore production.feel from a fresh log.")
            feel = {}
        items.append("<h3>Game feel and quality of life</h3>")
        for key, label in FEEL.items():
            line(label, field(feel, key, "Game feel"))
        if feel.get("verified") is not True:
            problems.append("Game feel needs a verified playtest and retest")
    else:
        line("Game feel", "Earlier log without a separate game feel review.")
    required, scenes = data.get("required", []), data.get("scenes", {})
    if not isinstance(required, list) or not all(k in SCENES for k in required) or not isinstance(scenes, dict):
        raise ValueError("Check production.required and production.scenes")
    if review_feel and any(k not in SCENES for k in scenes):
        raise ValueError("Check production.required and production.scenes for unknown scene names")
    cache, used = {}, set()
    mandatory = BASE_SCENES if review_feel else LEGACY_SCENES
    if version >= 4:
        profile = data.get("profile")
        if profile not in ("general", "party-rpg"):
            problems.append("Production needs a general or party-rpg profile")
        mandatory = (*BASE_SCENES, "payoff", *(PARTY_SCENES if profile == "party-rpg" else ()))
    hero_actor, hero_ranges = "", {}
    if (data.get("armed_hero", False) is not False or "hero_actor" in data or
            any(key in required or key in scenes for key in HERO_SCENES)):
        if version < 4 or data.get("armed_hero") is not True:
            problems.append("Armed hero scenes require a v4 log with production.armed_hero set to true")
        mandatory = (*mandatory, *HERO_SCENES)
        hero_actor = field(data, "hero_actor", "Production")
        line("Armed hero", hero_actor)
    items.append("<h3>Recorded moments</h3>")
    for key in dict.fromkeys([*mandatory, *required, *scenes]):
        initial = len(problems)
        row = scenes.get(key)
        tag = f"Scene {key}"
        label = SCENE_LABELS.get(key, key.capitalize())
        if not isinstance(row, dict):
            problems.append(f"{tag} is missing")
            line(label, "Missing")
            continue
        seen = field(row, "seen", tag)
        heard = "" if silent else field(row, "heard", tag)
        control = field(row, "control", tag) if review_feel and key in CONTROL_SCENES else ""
        outcomes = ""
        if key in HERO_SCENES:
            actor = field(row, "actor", tag)
            if actor and hero_actor and normalize(actor) != normalize(hero_actor):
                problems.append(f"{tag} actor must match production.hero_actor")
            outcomes += f"<br><b>Playable actor</b> · {escape(actor or 'Pending')}"
        if version >= 4:
            for name, heading in OUTCOMES.get(key, {}).items():
                detail = field(row, name, tag)
                outcomes += f"<br><b>{escape(heading)}</b> · {escape(detail or 'Pending')}"
            if key == "dialogue":
                if row.get("unskipped") is not True:
                    problems.append("Scene dialogue needs a complete unskipped exchange")
                else:
                    outcomes += "<br>Full exchange reviewed without skipping"
        if row.get("verified") is not True:
            problems.append(f"{tag} needs real-time review")
        clip = asset(row, "clip", tag, VIDEO)
        at = row.get("at")
        anchor = "Pending"
        if clip:
            try:
                from clip_check import inspect_clip
                key_hash = digests[clip]
                if key_hash not in cache:
                    cache[key_hash] = inspect_clip(clip, need_audio=not silent)
                info = cache[key_hash]
                if silent and info["sound"]:
                    raise ValueError("audio present in a declared silent game")
                if type(at) not in (int, float) or not max(0, info["times"][0]) <= at < info["end"] or not math.isfinite(at):
                    raise ValueError("timestamp must be in seconds inside the clip")
                frame = bisect_right(info["times"], at) - 1
                if (key_hash, frame) in used:
                    raise ValueError("choose a distinct moment for each scene")
                timestamp = f"{at:.3f}".rstrip("0").rstrip(".")
                fragment = str(at)
                if version >= 4:
                    through = row.get("through")
                    if type(through) not in (int, float) or not at < through <= info["end"]:
                        raise ValueError("through must be after at and within the clip")
                    stop = bisect_left(info["times"], through)
                    if stop <= frame + 1:
                        raise ValueError("capture the action through its outcome across multiple frames")
                    if info["changes"][stop - 1] == info["changes"][frame]:
                        raise ValueError("the selected interval contains only a still frame")
                    if key in HERO_SCENES:
                        ranges = hero_ranges.setdefault(key_hash, [])
                        for start, end, other in ranges:
                            if at < end and through > start:
                                raise ValueError(f"choose a hero interval that does not overlap {other}")
                        ranges.append((at, through, key))
                    fragment += f",{through}"
                    timestamp += "–" + f"{through:.3f}".rstrip("0").rstrip(".")
                used.add((key_hash, frame))
                anchor = f'<a href="{link(clip)}#t={fragment}">{escape(clip.name)} · {timestamp}s</a>'
            except (ImportError, ValueError) as exc:
                problems.append(f"{tag} · {exc}")
                anchor = escape(str(exc))
        observation = escape(seen) + ("<br>" + escape(heard) if heard else "")
        if control:
            observation += "<br><b>Control and response</b> · " + escape(control)
        observation += outcomes
        if len(problems) > initial:
            label += " · Pending"
        items.append(f"<p><strong>{escape(label)}</strong><span>{anchor}<br>{observation}</span></p>")
    if review_feel:
        line("Game feel review", "Pending" if len(problems) > start_count else "Marked verified by reviewer")
    return "".join(items)


def fingerprint(path):
    """Stream large evidence files. Decode stills with local FFmpeg when available."""
    digest = hashlib.sha256()
    with path.open("rb") as f:
        for piece in iter(lambda: f.read(1024 * 1024), b""):
            digest.update(piece)
        if path.suffix.lower() in IMAGES:
            f.seek(0)
            head = f.read(32)
            f.seek(-12, 2)
            tail = f.read()
            png = head.startswith(b"\x89PNG\r\n\x1a\n") and head[12:16] == b"IHDR" and b"IEND" in tail
            jpeg = head.startswith(b"\xff\xd8\xff") and b"\xff\xd9" in tail
            webp = head.startswith(b"RIFF") and head[8:16].startswith(b"WEBPVP8")
            if not (png or jpeg or webp):
                raise ValueError
            if shutil.which("ffmpeg"):
                subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-xerror", "-protocol_whitelist",
                                "file", "-i", str(path), "-map", "0:v:0", "-frames:v", "1", "-f", "null", "-"],
                               check=True, timeout=20, stderr=subprocess.DEVNULL)
    return digest.digest()


def normalize(value):
    return " ".join(value.casefold().split())


def check(log, path):
    root = path.parent
    problems, builds, shots, changes = [], set(), set(), set()
    digests, prior_frames, prior_proof = {}, set(), set()

    def field(obj, key, where="Log"):
        value = obj.get(key)
        if isinstance(value, str) and value.strip():
            return value.strip()
        problems.append(f"{where} needs {key}")
        return ""

    def asset(obj, key, where, types=IMAGES):
        name = field(obj, key, where)
        if not name:
            return None
        try:
            local = Path(name)
            if local.anchor or ":" in name or ".." in local.parts:
                raise ValueError
            p = (root / local).resolve(strict=True)
            if not p.is_relative_to(root) or not p.is_file() or p.suffix.lower() not in types or not p.stat().st_size:
                raise ValueError
            if path.samefile(p):
                raise ValueError
            if p not in digests:
                digests[p] = fingerprint(p)
            return p
        except (ValueError, OSError, RuntimeError, subprocess.SubprocessError):
            problems.append(f"{where} needs a valid local {key} file in the review folder")
            return None

    def link(p):
        return quote(p.relative_to(root).as_posix())

    def figure(label, p):
        body = '<div class="missing">Pending</div>'
        if p:
            url = link(p)
            body = f'<a href="{url}"><img loading="lazy" src="{url}" alt="{label}"></a>'
        return f"<figure>{body}<figcaption>{label}</figcaption></figure>"

    title = escape(field(log, "game") or "Untitled game")
    concept, baseline, final = [asset(log, k, "Log") for k in ("concept", "baseline", "final")]
    target = figure("Original concept", concept)
    hero = target + figure("First playable", baseline) + figure("Packaged build", final)
    designs = {digests[concept]} if concept else set()
    version = log.get("version", 1)
    if type(version) is not int or version not in range(1, VERSION + 1):
        raise ValueError("Unsupported review log version")
    interface = "<p>Interface evidence was not collected in this earlier log.</p>"
    if version >= 2 and "interface" not in log:
        problems.append("Missing interface review. Restore the interface fields from a fresh log.")
        interface = "<p>Interface design and playtest evidence pending.</p>"
    if "interface" in log:
        ui = log["interface"]
        if not isinstance(ui, dict):
            raise ValueError("Expected an interface object")
        shots_ui = {k: asset(ui, k, "Interface") for k in INTERFACE_FRAMES}
        hashes = [digests[p] for p in shots_ui.values() if p]
        if len(hashes) != len(set(hashes)):
            problems.append("Interface needs four distinct images")
        designs.update(digests[shots_ui[k]] for k in ("choice", "alternative") if shots_ui[k])
        if any(shots_ui[k] and digests[shots_ui[k]] in designs for k in ("in_play", "secondary")):
            problems.append("Use gameplay captures for interface in_play and secondary")
        frames = "".join(figure(label, shots_ui[k]) for k, label in INTERFACE_FRAMES.items())
        decision, review = (escape(field(ui, k, "Interface") or "Pending") for k in ("decision", "review"))
        interface = (f'<div class="frames comparison">{frames}</div><dl>'
                     f'<dt>Design decision</dt><dd>{decision}</dd>'
                     f'<dt>Playtest review</dt><dd>{review}</dd></dl>')
    if any(p and digests[p] in designs for p in (baseline, final)):
        problems.append("Replace concept copies with genuine gameplay captures")
    notes = {k: field(log, k) for k in NOTES}
    builds.add(normalize(notes["baseline_build"]))
    if baseline:
        prior_frames.add(digests[baseline])
    passes = log.get("passes", {})
    cycles = log.get("cycles", [])
    if not isinstance(passes, dict) or not isinstance(cycles, list):
        raise ValueError("Expected a passes object and a cycles array")
    checklist = "".join(f"<li><strong>{k}</strong>{escape(field(passes, k, 'Passes') or 'Pending')}</li>"
                        for k in PASSES)
    articles, count = [], 0
    for i, row in enumerate(cycles, 1):
        start = len(problems)
        tag = f"Cycle {i:02d}"
        if not isinstance(row, dict):
            raise ValueError(f"{tag} must be an object")
        issue = field(row, "issue", tag)
        data = {k: field(row, k, tag) for k in DETAILS}
        build = normalize(data["build"])
        change = normalize(data["change"])
        before, after = [asset(row, k, tag) for k in ("before", "after")]
        extra = asset(row, "proof", tag, PROOF) if row.get("proof") else None
        if row.get("verified") is not True:
            problems.append(f"{tag} lacks verified playtest and regression results")
        if build in builds or change in changes:
            problems.append(f"{tag} repeats a build or change")
        if before and after:
            if after in shots or before == after or after == baseline:
                problems.append(f"{tag} needs a fresh after capture")
            if digests[before] in designs or digests[after] in designs:
                problems.append(f"{tag} reuses the concept as gameplay")
            if digests[after] in prior_frames or digests[before] == digests[after]:
                duplicate = (digests[before], digests[after], *designs, digests.get(final))
                if not extra or digests[extra] in duplicate or digests[extra] in prior_frames | prior_proof:
                    problems.append(f"{tag} has repeated frames. Supply distinct evidence of the improvement")
        if len(problems) == start:
            count += 1
            builds.add(build)
            changes.add(change)
            shots.add(after)
            prior_frames.update((digests[before], digests[after]))
            if extra:
                prior_proof.add(digests[extra])
        else:
            tag += " · Pending"
        detail = "".join(f"<dt>{label}</dt><dd>{escape(data[k]) or 'Pending'}</dd>"
                         for k, label in DETAILS.items())
        if extra:
            detail += f'<dt>Evidence</dt><dd><a href="{link(extra)}">{escape(extra.name)}</a></dd>'
        frames = target + figure("Before", before) + figure("After", after)
        articles.append(f'<article><header><span>{tag}</span><h3>{escape(issue)}</h3></header>'
                        f'<div class="frames">{frames}</div><dl>{detail}</dl></article>')
    if count < MINIMUM:
        problems.append(f"{MINIMUM - count} more documented improvements required")
    production = production_review(log.get("production"), field, asset, link, digests, problems, version)
    if problems:
        diagnostics = "".join(f"<li>{escape(item)}</li>" for item in problems)
        production += f'<details><summary>Open evidence checks ({len(problems)})</summary><ul>{diagnostics}</ul></details>'
    note_html = "".join(f"<p><strong>{label}</strong>{escape(notes[k]) or 'Pending'}</p>"
                        for k, label in NOTES.items())
    if log.get("studio_version"):
        note_html = (f"<p><strong>Game Studio at start</strong>{escape(str(log['studio_version']))}</p>"
                     + note_html)
    if log.get("next"):
        note_html += f"<p><strong>Next action</strong>{escape(str(log['next']))}</p>"
    summary = f"{count} documented cycles · minimum {MINIMUM}"
    values = dict(TITLE=title, GAME=title, SUMMARY=summary,
                  STATUS="Evidence incomplete" if problems else "Records complete",
                  HERO=hero, INTERFACE=interface, CYCLES="".join(articles) or "<p>Awaiting the first cycle.</p>",
                  PASSES=checklist, NOTES=note_html, PRODUCTION=production)
    return values, problems


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("log", type=Path)
    mode = parser.add_mutually_exclusive_group()
    mode.add_argument("--init", action="store_true", help="Create a fresh log without overwriting")
    mode.add_argument("--report", help="New HTML filename beside the log, including for partial reviews")
    parser.add_argument("--release", action="store_true", help="Require the current evidence format for delivery")
    parser.add_argument("--party-rpg", action="store_true", help="Include character, dialogue, hub, party and loadout scenes")
    parser.add_argument("--armed-hero", action="store_true", help="Require a playable hero's movement, strikes and damage response")
    parser.add_argument("--scene", choices=[s for s in SCENES if s not in HERO_SCENES],
                        action="append", default=[], help="Add a review scene at initialization")
    args = parser.parse_args()
    if (args.party_rpg or args.armed_hero or args.scene) and not args.init:
        parser.error("--party-rpg, --armed-hero and --scene are for --init")
    if args.release and args.init:
        parser.error("--release checks an existing log")
    path = args.log.resolve()
    if path.suffix.lower() != ".json":
        parser.error("Choose a JSON log")
    if args.init:
        path.parent.mkdir(parents=True, exist_ok=True)
        with path.open("x", encoding="utf-8") as out:
            json.dump(blank(args.scene, args.party_rpg, args.armed_hero), out, indent=2)
        print(path)
        return 0
    record = json.loads(path.read_text(encoding="utf-8-sig"))
    if not isinstance(record, dict):
        raise ValueError("Expected a JSON object")
    if args.release and record.get("version") != VERSION:
        raise ValueError(f"Release requires version {VERSION}. Merge a fresh template and replay missing scenarios.")
    values, problems = check(record, path)
    if args.report:
        name = Path(args.report)
        if name.name != args.report or ":" in args.report or name.suffix.lower() != ".html":
            parser.error("Use a new .html filename without a directory")
        template = Path(__file__).resolve().parents[1] / "assets" / "quality-report.html"
        html = re.sub(r"@@([A-Z]+)@@", lambda m: values[m[1]], template.read_text(encoding="utf-8"))
        with (path.parent / name).open("x", encoding="utf-8") as out:
            out.write(html)
    print(values["SUMMARY"])
    for problem in problems:
        print("-", problem)
    return int(bool(problems))


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    try:
        sys.exit(main())
    except (OSError, ValueError, RuntimeError) as exc:
        sys.exit(f"Cannot process review: {exc}")
