"""Sample a local gameplay recording for visual review. Requires ffprobe and ffmpeg with drawtext."""

import argparse
import json
import math
import re
import subprocess
import tempfile
from fractions import Fraction
from pathlib import Path


def run(*command, cwd=None):
    result = subprocess.run(command, cwd=cwd, capture_output=True,
                            encoding="utf-8", errors="replace")
    if result.returncode:
        raise ValueError(f"{command[0]} failed: {result.stderr.strip()[-1400:]}")
    return result


def probe(source):
    cmd = ("ffprobe", "-v", "error", "-protocol_whitelist", "file")
    fields = ("format=start_time,duration,format_name,size:stream=index,codec_type,codec_name,start_time,"
              "width,height,avg_frame_rate,nb_frames,duration,channels,sample_rate:"
              "stream_disposition=attached_pic")
    data = json.loads(run(*cmd, "-show_entries", fields, "-of", "json", source).stdout)
    video = next((s for s in data.get("streams", []) if s.get("codec_type") == "video"
                  and not s.get("disposition", {}).get("attached_pic")), None)
    if video is None:
        raise ValueError("No playable video stream. Supply a local gameplay recording.")
    rate = video.get("avg_frame_rate", "0/0")
    video["capture_fps"] = float(Fraction(rate)) if rate != "0/0" else None
    # The extraction clock starts at the container origin, which can precede
    # the first video frame (e.g. a screen recording with an audio lead-in).
    origin = float(data["format"].get("start_time") or 0)
    duration = float(video.get("duration") or 0)
    if duration:
        duration += float(video.get("start_time", origin)) - origin
    else:
        duration = float(data["format"].get("duration") or 0)
    if not duration:
        # Browser MediaRecorder WebM files can lack both duration fields.
        packets = run(*cmd, "-select_streams", str(video["index"]), "-show_entries",
                      "packet=pts_time,duration_time", "-of", "csv=p=0", source).stdout
        for line in packets.splitlines():
            pts, length, *_ = line.split(",")
            if pts != "N/A":
                step = float(length) if length != "N/A" else 1 / (video["capture_fps"] or 30)
                duration = max(duration, float(pts) + step - origin)
    if not math.isfinite(duration) or duration <= 0:
        raise ValueError("No measurable video duration. Check or remux the recording.")
    return dict(source=str(source), duration_seconds=duration, video=video,
                audio=[s for s in data["streams"] if s.get("codec_type") == "audio"],
                container=data["format"])


def contact_sheet(folder, pts):
    # Base the grid on the actual number of samples, even for a single-frame clip.
    cols = min(4, math.ceil(math.sqrt(len(pts))))
    rows = math.ceil(len(pts) / cols)
    times = "+".join(f"{stamp}*eq(N,{idx})" for idx, stamp in enumerate(pts))
    graph = (
        f"settb=AVTB,setpts='{times}',scale=400:320:force_original_aspect_ratio=decrease,"
        r"pad=max(iw\,180):ih+30:(ow-iw)/2:0:color=0x101820,"
        r"drawtext=text='%{pts\:hms}':fontcolor=white:fontsize=17:x=10:y=h-22,"
        f"tile={cols}x{rows}:padding=4:margin=4:color=0x243243"
    )
    run("ffmpeg", "-hide_banner", "-nostdin", "-xerror", "-n", "-i", "frame-%03d.png",
        "-vf", graph, "-frames:v", "1", "-update", "1", "contact-sheet.png", cwd=folder)


def extract(report, folder, start, end, count):
    # Use presentation timestamps, including variable frame rate recordings.
    # Pick the first real frame in each occupied interval. Never duplicate frames.
    first, stop = math.ceil(start * 1e6), math.ceil(end * 1e6)
    if first >= stop:
        raise ValueError("Sample window is shorter than a microsecond.")

    def bucket(pts):
        return f"floor(({pts}-{first})*{count}/{stop-first})"

    graph = (f"settb=AVTB,trim=start_pts={first}:end_pts={stop},"
             f"select='isnan(prev_selected_pts)+gt({bucket('pts')},{bucket('prev_selected_pts')})',"
             "showinfo=checksum=0")
    result = run("ffmpeg", "-hide_banner", "-nostdin", "-nostats", "-xerror", "-n",
                 "-protocol_whitelist", "file", "-copyts", "-start_at_zero",
                 "-ss", f"{start:.9f}", "-i", report["source"], "-map", f"0:{report['video']['index']}",
                 "-vf", graph, "-fps_mode", "passthrough", "frame-%03d.png", cwd=folder)
    pts = re.findall(r"Parsed_showinfo[^\n]*?\bn:\s*\d+\s+pts:\s*(-?\d+)", result.stderr)
    frames = sorted(folder.glob("frame-*.png"))
    if not frames:
        raise ValueError("No frame starts in this interval. Widen the sample window.")
    if len(pts) != len(frames):
        raise ValueError("Incomplete samples. Check ffmpeg output and recording.")
    contact_sheet(folder, pts)
    report.update(start_seconds=start, end_seconds=end, requested_count=count,
                  contact_sheet="contact-sheet.png", samples=[])
    for frame, stamp in zip(frames, pts):
        seconds = int(stamp) / 1e6
        name = f"{frame.stem}-{seconds:.6f}s.png"
        frame.rename(folder / name)
        report["samples"].append(dict(file=name, seconds=seconds))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("input", type=Path)
    parser.add_argument("--out", type=Path, required=True, help="New or empty output folder")
    parser.add_argument("--count", type=int, default=12, help="Maximum frames, 1–36 (default 12)")
    parser.add_argument("--start", type=float, default=0, help="First second, inclusive")
    parser.add_argument("--end", type=float, help="Last second, exclusive (default end of video)")
    args = parser.parse_args()
    if not args.input.is_file():
        parser.error("Supply a local video file.")
    if not 1 <= args.count <= 36:
        parser.error("--count must be between 1 and 36")
    try:
        report = probe(args.input.resolve())
        duration = report["duration_seconds"]
        end = duration if args.end is None else min(args.end, duration)
        if not 0 <= args.start < end:
            parser.error(f"Require 0 <= start < end within a {duration:g} second recording.")
        args.out.mkdir(parents=True, exist_ok=True)
        if any(args.out.iterdir()):
            parser.error("Use a new or empty output directory to preserve earlier reviews.")
        with tempfile.TemporaryDirectory(dir=args.out) as tmp:
            stage = Path(tmp)
            extract(report, stage, args.start, end, args.count)
            (stage / "metadata.json").write_text(json.dumps(report, indent=2) + "\n", encoding="utf-8")
            for output in stage.iterdir():
                output.rename(args.out / output.name)
        print(f"{len(report['samples'])} samples, contact-sheet.png and metadata.json in {args.out}")
    except (OSError, ValueError) as exc:
        parser.error(str(exc))


if __name__ == "__main__":
    main()
