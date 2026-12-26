import json
import math
from pathlib import Path
import re
import subprocess


def inspect_clip(path, need_audio=True):
    """Check a short local capture for changing pixels and nonzero decoded audio.

    Duration is the decoded video span. These checks cannot judge gameplay,
    audibility or sync. Even compression noise can make two frames different.
    """
    path = Path(path).absolute()
    if path.as_posix().startswith("//") or not path.is_file():
        raise ValueError("expected a local clip file")

    def run(tool, *args):
        try:
            return subprocess.run([tool, "-protocol_whitelist", "file", *args],
                                  capture_output=True, encoding="utf-8", errors="replace",
                                  check=True, timeout=180)
        except OSError as exc:
            raise ValueError(f"{tool} unavailable") from exc
        except subprocess.TimeoutExpired as exc:
            raise ValueError(f"{tool} timed out") from exc
        except subprocess.CalledProcessError as exc:
            raise ValueError(f"{tool} could not read or decode clip") from exc

    probe = run("ffprobe", "-v", "error", "-of", "json", "-show_entries",
                "stream=index,codec_type:stream_disposition=default,attached_pic", "-i", path)
    streams = json.loads(probe.stdout).get("streams", [])

    def primary(kind):
        tracks = (s for s in streams if s.get("codec_type") == kind
                  and not s["disposition"]["attached_pic"])
        return max(tracks, key=lambda s: s["disposition"]["default"], default=None)

    video, audio = primary("video"), primary("audio")
    if not video:
        raise ValueError("missing video track")
    if need_audio and not audio:
        raise ValueError("missing audio track")

    # Use the input time base. MediaRecorder WebM often omits container duration.
    args = ["-map", f"0:{video['index']}", "-fps_mode", "passthrough",
            "-enc_time_base", "demux", "-f", "framemd5", "-"]
    if audio:
        args += ["-map", f"0:{audio['index']}", "-af",
                 "astats=measure_perchannel=none:measure_overall=Peak_level", "-f", "null", "-"]
    decoded = run("ffmpeg", "-nostdin", "-hide_banner", "-nostats", "-xerror", "-i", path, *args)
    rows = [line.split(",") for line in decoded.stdout.splitlines() if line.startswith("0,")]
    if len({r[5] for r in rows}) < 2:
        raise ValueError("need two distinct decoded video frames")
    base = re.search(r"^#tb 0: (\d+)/(\d+)", decoded.stdout, re.M)
    if not base:
        raise ValueError("missing decoded video timing")
    # Keep the initial video offset relative to audio for playable #t links.
    num, den = int(base[1]), int(base[2])
    if not num or not den:
        raise ValueError("invalid video time base")
    rows.sort(key=lambda r: int(r[2]))
    times = [int(r[2]) * num / den for r in rows]
    # A clip may move outside the submitted range but freeze during the test.
    changes = [0]
    for previous, current in zip(rows, rows[1:]):
        changes.append(changes[-1] + (previous[5] != current[5]))
    end = max(int(r[2]) + int(r[3]) for r in rows) * num / den
    duration = end - times[0]
    if duration <= 0 or times[-1] <= times[0]:
        raise ValueError("invalid video duration")

    peaks = re.findall(r"\[Parsed_astats_[^\]]+\]\s+Peak level dB: (\S+)", decoded.stderr)
    if audio and not peaks:
        raise ValueError("could not measure audio")
    sound = any(math.isfinite(float(p)) for p in peaks)  # digital silence is -inf
    if need_audio and not sound:
        raise ValueError("silent default audio track")
    return {"duration": duration, "sound": sound, "frames": len(rows),
            "times": times, "changes": changes, "end": end}
