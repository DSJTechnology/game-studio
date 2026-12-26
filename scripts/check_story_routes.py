"""Compare expected consequences with observed checkpoints from a game test.

python -B check_story_routes.py expected.json observed.json

Each file maps route IDs to an ordered list of checkpoints. Example plan:
{"private": [{"at":"offer","recipient":"family","witness":"Ana"},
             {"at":"return","told_crowd":false,"letters_sent":1},
             {"at":"reload","told_crowd":false,"letters_sent":1}],
 "public":  [{"at":"offer","recipient":"town","witness":"Ana"},
             {"at":"return","told_crowd":true,"letters_sent":1},
             {"at":"reload","told_crowd":true,"letters_sent":1}]}

Write expectations from the player-facing promise before running the game.
Export observed checkpoints from actual handlers in encounter order. Select
the same named moments in each run. Use occurrence labels for intended repeats.
Extra facts are allowed. Extra checkpoints or routes are reported. Fields
hold strings, integer counts, booleans or null. Missing differs from null.
Use stable person IDs. Check the actual words and performance in play too.

Exit 0 for a match, 1 for discrepancies, 2 for invalid data or file errors.
"""
import argparse
import json
from pathlib import Path


def unique_fields(pairs):
    obj = dict(pairs)
    if len(obj) != len(pairs):
        raise ValueError("Duplicate JSON key")
    return obj


def read_routes(path, *, plan=False):
    routes = json.loads(path.read_text(encoding="utf-8-sig"), object_pairs_hook=unique_fields)
    if not isinstance(routes, dict) or (plan and not routes):
        raise ValueError(f"{path} needs a route map with at least one planned route")
    for name, rows in routes.items():
        if not name.strip() or not isinstance(rows, list) or (plan and not rows):
            raise ValueError(f"Invalid route or checkpoint list at {name!r}")
        labels = set()
        for index, row in enumerate(rows):
            label = row.get("at") if isinstance(row, dict) else None
            if not isinstance(label, str) or not label.strip():
                raise ValueError(f"{name}[{index}] needs a checkpoint name in 'at'")
            if plan and (len(row) < 2 or label in labels):
                raise ValueError(f"{name}/{label} needs a unique name and at least one expectation")
            labels.add(label)
            for key, value in row.items():
                if not key.strip() or (value is not None and type(value) not in (bool, int, str)):
                    raise ValueError(f"Invalid fact at {name}/{label}/{key}")
    return routes


def compare(plan, observed):
    for route in sorted(set(observed) - set(plan)):
        yield dict(route=route, issue="unplanned_route")
    for route, expected in plan.items():
        if route not in observed:
            yield dict(route=route, issue="missing_route")
            continue
        actual = observed[route]
        order = [row["at"] for row in expected]
        seen = [row["at"] for row in actual]
        if seen != order:
            yield dict(route=route, issue="checkpoint_sequence", expected=order, observed=seen)
        by_id = {row["at"]: row for row in actual}
        for row in expected:
            label = row["at"]
            if label not in by_id:
                continue
            got = by_id[label]
            for key, wanted in row.items():
                detail = dict(route=route, at=label, field=key, expected=wanted)
                if key not in got:
                    yield dict(detail, issue="missing_fact")
                elif type(got[key]) is not type(wanted) or got[key] != wanted:
                    yield dict(detail, issue="wrong_fact", observed=got[key])


def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("expected", type=Path)
    parser.add_argument("observed", type=Path)
    args = parser.parse_args()
    try:
        if args.expected.samefile(args.observed):
            raise ValueError("Provide separate expected and observed files")
        plan = read_routes(args.expected, plan=True)
        observed = read_routes(args.observed)
        issues = list(compare(plan, observed))
    except (OSError, ValueError, RecursionError) as exc:
        print(json.dumps(dict(ok=False, error=str(exc))))
        return 2
    print(json.dumps(dict(ok=not issues, planned=len(plan), observed=len(observed), issues=issues)))
    return int(bool(issues))


if __name__ == "__main__":
    raise SystemExit(main())
