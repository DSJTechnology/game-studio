"""Run python -B check_contacts.py trace.json (or - for stdin).

{"units":"m","limits":{"max_gap_s":0.02,"drift":0.005,"path":0.01,
 "clearance":0.003,"penetration":0.002},
 "contacts":[{"point":"L.heel","start":0,"end":0.016}],
 "samples":[{"t":0,"points":{"L.heel":[0,0,0]}},
            {"t":0.016,"points":{"L.heel":[0,0,0]}}]}

Specify expected contact windows independently of observed foot height. Use
separate heel and ball windows for a roll. Times are seconds, endpoints
inclusive. Export evaluated [x,y,z] in a consistent frame attached to the
support, with y the signed distance above its surface. Use the same distance
units for all four spatial budgets. The example limits are illustrative.

Each window needs at least two samples. Every in-window frame must contain
the point. Gaps include both window edges. Drift is peak XZ distance from
the first sample. Path is accumulated XZ travel. JSON output, exit 0 for
pass, 1 for contact or sampling failures, 2 for malformed input.
"""
import argparse
from bisect import bisect_left, bisect_right
import json
import math
from pathlib import Path
import sys


def require(condition, message):
    if not condition:
        raise ValueError(message)


def fields(row, keys, tag):
    require(isinstance(row, dict) and set(row) == set(keys.split()), f"{tag} needs {keys}")


def number(value, tag):
    require(type(value) in (int, float) and math.isfinite(value), f"{tag} needs a finite number")
    return value


def measure(window, times, samples, limits):
    point, start, end = window["point"], window["start"], window["end"]
    frames = samples[bisect_left(times, start):bisect_right(times, end)]
    trace = [(f["t"], f["points"][point]) for f in frames if point in f["points"]]
    missing = len(frames) - len(trace)
    issues = []
    if missing:
        issues.append("missing_point")
    if len(trace) < 2:
        issues.append("missing_window" if not trace else "too_few_samples")

    edges = [start, *(t for t, _ in trace), end]
    gaps = [(b - a, a, b) for a, b in zip(edges, edges[1:])]
    gap, left, right = max(gaps)
    metrics = dict(max_gap_s=gap, drift=None, path=None, clearance=None, penetration=None)
    result = dict(window, samples=len(trace), missing=missing, gap_at_s=[left, right],
                  measured=metrics, issues=issues)
    if trace:
        low = min(pos[1] for _, pos in trace)
        high = max(pos[1] for _, pos in trace)
        result["signed_y_range"] = [low, high]
        metrics.update(clearance=max(0, high), penetration=max(0, -low))
    if len(trace) >= 2:
        xz = [(x, z) for _, (x, y, z) in trace]
        drift, when = max((math.dist(xz[0], p), t) for (t, _), p in zip(trace, xz))
        result["peak_drift_at_s"] = when
        metrics.update(drift=drift, path=math.fsum(math.dist(a, b) for a, b in zip(xz, xz[1:])))
    for key, value in metrics.items():
        if value is not None and value > limits[key] and not math.isclose(value, limits[key], rel_tol=1e-12):
            issues.append(key)
    return result


def check(data):
    fields(data, "units limits contacts samples", "trace")
    units, limits = data["units"], data["limits"]
    require(isinstance(units, str) and units.strip(), "Specify distance units")
    fields(limits, "max_gap_s drift path clearance penetration", "limits")
    for key, value in limits.items():
        require(number(value, key) >= 0, f"{key} cannot be negative")
    require(limits["max_gap_s"] > 0, "max_gap_s must be positive")
    samples, contacts = data["samples"], data["contacts"]
    require(isinstance(samples, list), "samples must be an array")
    require(isinstance(contacts, list) and contacts, "Supply at least one intended contact")
    times = []
    for i, frame in enumerate(samples):
        tag = f"samples[{i}]"
        fields(frame, "t points", tag)
        t = number(frame["t"], tag)
        require(not times or t > times[-1], f"{tag} times must strictly increase")
        times.append(t)
        require(isinstance(frame["points"], dict), f"{tag} needs a points object")
        for name, pos in frame["points"].items():
            require(name.strip() and isinstance(pos, list) and len(pos) == 3, f"{tag} needs named [x,y,z] points")
            for value in pos:
                number(value, f"{tag} {name}")
    results = []
    for i, window in enumerate(contacts):
        tag = f"contacts[{i}]"
        fields(window, "point start end", tag)
        require(isinstance(window["point"], str) and window["point"].strip(), f"{tag} needs a point name")
        require(number(window["start"], tag) < number(window["end"], tag), f"{tag} needs start < end")
        results.append(measure(window, times, samples, limits))
    failed = sum(bool(row["issues"]) for row in results)
    return dict(ok=not failed, units=units, limits=limits, failed=failed, contacts=results)


def unique_fields(pairs):
    obj = dict(pairs)
    require(len(obj) == len(pairs), "Duplicate JSON key")
    return obj


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("trace", help="UTF-8 JSON file or -")
    args = parser.parse_args()
    try:
        raw = sys.stdin.buffer.read() if args.trace == "-" else Path(args.trace).read_bytes()
        report = check(json.loads(raw.decode("utf-8-sig"), object_pairs_hook=unique_fields))
        print(json.dumps(report, allow_nan=False))
    except (OSError, ValueError, OverflowError, RecursionError) as exc:
        print(json.dumps({"ok": False, "error": str(exc)}))
        raise SystemExit(2)
    raise SystemExit(int(not report["ok"]))
