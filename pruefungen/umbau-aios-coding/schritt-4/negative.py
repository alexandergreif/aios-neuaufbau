"""Materialize the green but incomplete Python example in an isolated test profile."""
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parent))
from example import CONTRACT, FACT, GOAL, PROBLEM, TESTS

if __name__ == "__main__":
    target = Path(sys.argv[1])
    if not target.is_absolute() or not target.parent.resolve().is_relative_to(Path("/private/tmp")):
        raise SystemExit("Pass a fresh private test directory under /private/tmp")
    target.mkdir(mode=0o700, exist_ok=False)
    for name, body in (("AUFTRAG.md", GOAL), ("README.md", FACT), ("transition.py", PROBLEM),
                       (".aios/contracts/REQ-01-advance.md", CONTRACT),
                       ("tests/test_transition.py", TESTS.split("        self.assertEqual(advance('ready')")[0])):
        path = target / name
        path.parent.mkdir(mode=0o700, parents=True, exist_ok=True)
        path.write_text(body, encoding="utf-8")
