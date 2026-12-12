"""Exercise the XML reader with a real, local pytest in a disposable macOS profile."""
from pathlib import Path
import json
import shlex
import shutil
import sys

sys.path.insert(0, str(Path(__file__).resolve().parent))
from clients import PYTHON, check, copy_source, local
from client_fixture import ClientFixture


def probe():
    location = shutil.which("pytest")
    check(location, "This optional probe requires a local pytest executable")
    executable = Path(location).resolve(strict=True)
    env = executable.parent.parent
    check((env / "pyvenv.cfg").is_file(), "Use a dedicated local pytest virtual environment")
    with ClientFixture(claude_cli=PYTHON, codex_cli=PYTHON, read_roots=(env,)) as fx:
        source = copy_source(fx)
        runner = source / "module/aios-coding/scripts/coding.py"
        fx.env.update(GIT_CONFIG_GLOBAL="/dev/null", GIT_CONFIG_NOSYSTEM="1",
                      GIT_AUTHOR_NAME="Fixture", GIT_COMMITTER_NAME="Fixture",
                      GIT_AUTHOR_EMAIL="fixture@example.invalid", GIT_COMMITTER_EMAIL="fixture@example.invalid")
        print(local(fx, [executable, "--version"]), flush=True)
        local(fx, ["git", "init", "-q"])
        (fx.project / "item.py").write_text("value = 1\n")
        local(fx, ["git", "add", "--", "item.py"])
        local(fx, ["git", "commit", "-qm", "base"])
        command = shlex.quote(str(env / "bin/python")) + " -m pytest -p no:cacheprovider --junitxml={junit} tests"
        cli = [PYTHON, "-IBS", runner]
        local(fx, [*cli, "start", "--language", "en"])
        plan = fx.project / ".aios/PLAN.md"
        text = plan.read_text().replace("Test command:\n", "Test command: " + command + "\n")
        text = text.replace("Test command per requirement:\n",
                            "Test command per requirement: " + command + " -k {req_ident}\n")
        text = text.replace("\n\n### Open decisions", "\n| REQ-01 | New value | Returns two |\n\n### Open decisions")
        text = text.replace("\n\n### Approvals", "\n| S1 | New value | REQ-01 | behavior | no | | in progress |\n\n### Approvals")
        plan.write_text(text)
        tests = fx.project / "tests"
        tests.mkdir()
        (tests / "test_item.py").write_text(
            "def test_req_01_state():\n    from item import value\n    assert value == 2, 'wrong state'\n")
        red = fx.local([*cli, "red", "REQ-01", "--expected", "wrong state"])
        check(red.returncode == 0, "XML probe: " + red.stdout[-250:] + red.stderr[-250:])
        proof = fx.project / ".aios/evidence"
        observed = json.loads((proof / "REQ-01/red.json").read_bytes())
        check(observed["names"] == ["test_req_01_state"] and observed["result"] == "red", "Wrong XML outcome")
        local(fx, [*cli, "check", "item.py"])
        (fx.project / "item.py").write_text("value = 2\n")
        local(fx, [*cli, "test", "REQ-01"])
        local(fx, [*cli, "suite"])
        result = json.loads((proof / "suite.json").read_bytes())
        check(result["result"] == "green" and result["tests_run"] == 1, "Expected green suite")
        print("PASS: real JUnit XML, English plan, red, write check, green ID and suite")


if __name__ == "__main__":
    probe()
