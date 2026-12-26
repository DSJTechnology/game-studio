"""Run python -B check_ui_layout.py layout.json on visible, post-layout UI.

{"cases":[{"name":"small","viewport":[800,600],"safe":[0,8,800,584],"items":[
  {"id":"ally","rect":[10,20,150,36],"group":"frames","hit":[8,18,156,42]},
  {"id":"name","rect":[14,24,102,18],"clip":[10,20,150,36]}]}]}

Use untrimmed [x,y,width,height] bounds in screen coordinates. Optional safe
defaults to the viewport. Supply clip for a containing mask. Only visual peers
with the same explicit group must be disjoint. All supplied hit boxes share
hit_group "controls" unless explicitly separated for intentional input layers.
"""
import argparse
from decimal import Decimal, DecimalException
import json
from pathlib import Path


def require(ok, message):
    if not ok:
        raise ValueError(message)


def bounds(values, tag):
    require(isinstance(values, list) and len(values) == 4 and
            all(type(v) in (int, Decimal) for v in values), f"{tag} needs [x,y,width,height]")
    x, y, w, h = values
    require(w > 0 and h > 0, f"{tag} needs positive dimensions")
    return x, y, x + w, y + h


def contains(outer, inner):
    return (outer[0] <= inner[0] and outer[1] <= inner[1] and
            outer[2] >= inner[2] and outer[3] >= inner[3])


def describe(box):
    l, t, r, b = box
    return f"[{l}, {t}, {r-l}, {b-t}]"


def rows(obj, key, identity, keys):
    require(isinstance(obj, dict) and isinstance(obj.get(key), list) and obj[key],
            f"Expected a nonempty {key} array")
    seen = set()
    for index, row in enumerate(obj[key]):
        tag = f"{key}[{index}]"
        require(isinstance(row, dict) and not row.keys() - keys, f"{tag} malformed or unexpected fields")
        for k in {identity, "group", "hit_group"} & row.keys():
            require(isinstance(row[k], str) and row[k].strip(), f"{tag} invalid {k}")
        name = row.get(identity)
        require(name and name not in seen, f"{tag} missing or duplicate {identity}")
        seen.add(name)
        yield name, row


def check(case, name):
    size = case.get("viewport")
    require(isinstance(size, list) and len(size) == 2, f"{name} needs viewport [width,height]")
    viewport = bounds([0, 0, *size], name)
    safe = bounds(case.get("safe", [0, 0, *size]), f"{name} safe")
    require(contains(viewport, safe), f"{name} safe area outside viewport")
    peers = {}
    keys = {"id", "rect", "clip", "group", "hit", "hit_group"}
    for ident, item in rows(case, "items", "id", keys):
        tag = f"{name} / {ident}"
        require("hit" in item or "hit_group" not in item, f"{tag} hit_group without hit")
        limits = {"safe": safe}
        if "clip" in item:
            limits["clip"] = bounds(item["clip"], f"{tag} clip")
        for key, group in (("rect", item.get("group")), ("hit", item.get("hit_group", "controls"))):
            if key == "hit" and key not in item:
                continue
            box = bounds(item.get(key), f"{tag} {key}")
            for limit, outer in limits.items():
                if not contains(outer, box):
                    yield f"{tag} {key} {describe(box)} exceeds {limit} {describe(outer)}"
            if group is None:
                continue
            others = peers.setdefault((key, group), [])
            for other, prev in others:
                l, t = max(box[0], prev[0]), max(box[1], prev[1])
                r, b = min(box[2], prev[2]), min(box[3], prev[3])
                if r > l and b > t:
                    yield f"{tag} and {other} {key} overlap in {group} at {describe((l, t, r, b))}"
            others.append((ident, box))


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("layout", type=Path)
    args = parser.parse_args()
    try:
        data = json.loads(args.layout.read_text(encoding="utf-8-sig"), parse_float=Decimal)
        require(isinstance(data, dict) and set(data) == {"cases"}, "Expected an object with a cases array")
        cases = rows(data, "cases", "name", {"name", "viewport", "safe", "items"})
        issues = [issue for name, case in cases for issue in check(case, name)]
    except (OSError, ValueError, DecimalException, RecursionError) as exc:
        parser.error(str(exc))
    print(*issues, f"Checked {len(data['cases'])} layout(s). Found {len(issues)} violation(s).", sep="\n")
    raise SystemExit(int(bool(issues)))
