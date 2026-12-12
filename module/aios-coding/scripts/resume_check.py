"""Compare a fresh session's exact JSON response on stdin with a withheld expectation."""
import argparse
import json
import re
import sys


def parse(data):
    def unique(pairs):
        if len(pairs) != len(dict(pairs)):
            raise ValueError("Duplicate response field")
        return dict(pairs)
    value = json.loads(data, object_pairs_hook=unique)
    if (not isinstance(value, dict) or set(value) != {"last_verified", "next_open"} or
            any(item is not None and not (isinstance(item, str) and re.fullmatch(r"S[1-9]\d*", item))
                for item in value.values())):
        raise ValueError("Expected last_verified and next_open as step IDs or null")
    return value


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--expected", required=True, help="Separate JSON object")
    args = parser.parse_args()
    try:
        if parse(sys.stdin.read()) != parse(args.expected):
            raise ValueError("Unexpected resume state")
    except ValueError as exc:
        print(str(exc), file=sys.stderr)
        return 1
    print("OK")
    return 0


if __name__ == "__main__":
    sys.exit(main())
