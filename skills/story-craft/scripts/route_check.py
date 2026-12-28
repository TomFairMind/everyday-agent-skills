"""Check a small explicit choice map for reachable states with no way to finish."""

from argparse import ArgumentParser
import json
import sys


def unique_states(pairs):
    result = {}
    for key, value in pairs:
        if key in result:
            raise ValueError(f"Duplicate state {key!r}. Give each variant a distinct name.")
        result[key] = value
    return result


def walk(links, starts):
    seen = set(starts)
    pending = list(seen)
    while pending:
        for target in links[pending.pop()]:
            if target not in seen:
                seen.add(target)
                pending.append(target)
    return seen


def check_routes(links, start, endings):
    """Treat designated endings as terminal. All available choices must be listed."""
    if not isinstance(links, dict) or start not in links or not endings:
        raise ValueError("Supply a map, a known starting state and at least one ending.")
    for end in endings:
        if end not in links or links[end] != []:
            raise ValueError(f"Ending {end!r} must be present with no choices.")
    incoming = {name: [] for name in links}
    for name, targets in links.items():
        if not isinstance(targets, list):
            raise ValueError(f"Choices for {name!r} must be a list.")
        for target in targets:
            if not isinstance(target, str) or target not in links:
                raise ValueError(f"Unknown destination {target!r} from {name!r}.")
            incoming[target].append(name)
    reachable = walk(links, [start])
    can_finish = walk(incoming, endings)
    return {"no_exit": sorted(reachable - can_finish),
            "unreachable_endings": sorted(set(endings) - reachable)}


if __name__ == "__main__":
    parser = ArgumentParser(description=__doc__ + " Read a JSON map from stdin.")
    parser.add_argument("start")
    parser.add_argument("endings", nargs="+")
    args = parser.parse_args()
    try:
        print(json.dumps(check_routes(json.load(sys.stdin, object_pairs_hook=unique_states), args.start, args.endings),
                         ensure_ascii=False))
    except ValueError as error:
        parser.error(str(error))
