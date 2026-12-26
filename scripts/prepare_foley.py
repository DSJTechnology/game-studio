"""Trim an authorized local recording into mono point-source takes. No synthesis.

python prepare_foley.py recording.wav --cuts cuts.json --out fresh-directory
See references/foley.md for the cut list format, monitoring and mixing guidance.
"""

import argparse
import array
import json
import math
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile
import wave

RATE = 48000


def checked(value, name):
    if type(value) not in (int, float) or not math.isfinite(value):
        raise ValueError(f"{name} must be a finite number")
    return value


def db(x):
    return 20 * math.log10(x)


def prepare(source, cut, args, path):
    start = checked(cut["start"], "start")
    end = checked(cut["end"], "end")
    attack = checked(cut.get("fade_in", 0.003), "fade_in")
    release = checked(cut.get("fade_out", 0.025), "fade_out")
    duration = end - start
    if start < 0 or duration <= 0 or min(attack, release) < 0 or attack + release > duration + 1e-9:
        raise ValueError("require 0 <= start < end and nonnegative fades fitting inside the take")

    # Decode up to the cut so compressed audio has its full history at contact.
    # Seeking straight into a compressed stream can silently erase the attack.
    first, stop = round(start * RATE), round(end * RATE)
    filters = ["asetpts=PTS-STARTPTS", f"aresample={RATE}",
               f"atrim=start_sample={first}:end_sample={stop}", "asetpts=PTS-STARTPTS"]
    if args.highpass_hz:
        filters.append(f"highpass=f={args.highpass_hz}")
    if attack:
        filters.append(f"afade=t=in:st=0:d={attack:.9f}")
    if release:
        filters.append(f"afade=t=out:st={max(0, duration-release):.9f}:d={release:.9f}")
    proc = subprocess.run([
        "ffmpeg", "-nostdin", "-v", "error", "-xerror", "-protocol_whitelist", "file",
        "-i", str(source),
        "-map", "0:a:0", "-ac", "1", "-af", ",".join(filters), "-ar", str(RATE),
        "-f", "f32le", "pipe:1"], capture_output=True)
    if proc.returncode:
        raise ValueError(proc.stderr.decode(errors="replace")[-600:])
    samples = array.array("f", proc.stdout)
    if sys.byteorder == "big":
        samples.byteswap()
    if not samples or len(samples) != stop - first:
        raise ValueError("incomplete take, check the source duration and cut boundaries")
    rms = math.sqrt(sum(s*s for s in samples) / len(samples))
    if not math.isfinite(rms) or rms <= 1e-7:
        raise ValueError("silent or invalid audio, check channels and source region")
    peak = max(map(abs, samples))
    # Enforce the peak after rounding to a 16-bit PCM sample.
    peak_limit = min(32767, int(32768 * 10 ** (args.peak_dbfs / 20)))
    gain = min(32768 * 10 ** (args.target_dbfs / 20) / rms, peak_limit / peak)
    pcm = array.array("h", (round(s * gain) for s in samples))
    output_peak = max(map(abs, pcm)) / 32768
    output_rms = math.sqrt(sum(s*s for s in pcm) / len(pcm)) / 32768
    if not output_peak:
        raise ValueError("take falls below PCM resolution, increase the level")
    if sys.byteorder == "big":
        pcm.byteswap()
    with wave.open(str(path), "wb") as output:
        output.setparams((1, 2, RATE, 0, "NONE", "not compressed"))
        output.writeframes(pcm.tobytes())
    return dict(cut, file=path.name, frames=len(samples), fade_in=attack, fade_out=release,
                gain_db=round(db(gain / 32768), 2), rms_dbfs=round(db(output_rms), 2),
                peak_dbfs=round(db(output_peak), 2))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("recording", type=Path)
    parser.add_argument("--cuts", type=Path, required=True, help="JSON with takes in seconds")
    parser.add_argument("--out", type=Path, required=True, help="New output directory")
    parser.add_argument("--target-dbfs", type=float, default=-24, help="Per-take RMS target")
    parser.add_argument("--peak-dbfs", type=float, default=-6, help="Sample peak ceiling")
    parser.add_argument("--highpass-hz", type=float, default=0, help="Optional rumble filter (off by default)")
    args = parser.parse_args()
    if not args.recording.is_file() or not args.cuts.is_file():
        parser.error("provide an existing local recording and JSON cut list")
    if args.out.exists():
        parser.error("choose a new output directory to preserve prior edits")
    if not (-90 <= args.target_dbfs <= args.peak_dbfs <= 0 and 0 <= args.highpass_hz < RATE/2):
        parser.error("require -90 <= target <= peak <= 0 dBFS and a filter below 24 kHz")
    if not shutil.which("ffmpeg"):
        parser.error("FFmpeg is required on PATH")
    try:
        spec = json.loads(args.cuts.read_text(encoding="utf-8-sig"))
        takes = spec["takes"]
        if not isinstance(takes, list) or not takes:
            raise ValueError("takes must be a nonempty list")
        args.out.parent.mkdir(parents=True, exist_ok=True)
        with tempfile.TemporaryDirectory(dir=args.out.parent) as scratch:
            bank = Path(scratch) / "bank"
            bank.mkdir()
            results = []
            for i, cut in enumerate(takes, 1):
                if not isinstance(cut, dict):
                    raise ValueError(f"Take {i}: expected an object with start and end")
                try:
                    results.append(prepare(args.recording.resolve(), cut, args, bank / f"take-{i:02d}.wav"))
                except (KeyError, ValueError, TypeError, OverflowError) as error:
                    raise ValueError(f"Take {i}: {error}") from error
            spec.update(recording=args.recording.name, rate=RATE, channels=1, takes=results,
                        target_dbfs=args.target_dbfs, peak_dbfs=args.peak_dbfs, highpass_hz=args.highpass_hz)
            (bank / "bank.json").write_text(json.dumps(spec, indent=2, allow_nan=False)+"\n", encoding="utf8")
            bank.rename(args.out)
    except (KeyError, OSError, ValueError, TypeError) as error:
        parser.error(str(error))
    print(f"Prepared {len(takes)} takes in {args.out}. Check bank.json and audition with gameplay.")


if __name__ == "__main__":
    main()
