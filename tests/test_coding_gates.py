"""Real child processes, real index and independently constructed test results."""

from coding_case import ProjectCase

PLAN = ".aios/PLAN.md"
NOTES = ".aios/NOTIZEN.md"
REQ = ".aios/belege/REQ-01/"
SUITE = ".aios/belege/suite.json"
TEST = "tests/test_values.py"
CODE = "value.py"
GOOD = "def value():\n    return 2\n"
BAD = "def value():\n    return 1\n"
TESTS = """import unittest
from value import value
class Values(unittest.TestCase):
    def test_req_01_value(self):
        self.assertEqual(value(), 2, 'missing result')
"""
CONTRACT = """# Contract

Anforderungen: REQ-01
Schnittstelle: value()

## Sollfall
Liefert 2.
## Fehler- und Grenzfälle
Keine Eingabe.
## Bestand und Rückfallweg
Vorige Funktion bleibt bis zum Austausch erhalten.
## Tests
test_req_01_value
"""


class BehaviorCase(ProjectCase):
    def baseline(self, **options):
        self.write(CODE, BAD)
        self.base = self.commit("baseline")
        text = self.setup_plan(**options)
        self.write(TEST, TESTS)
        return text

    def red(self, ok=True, expected="missing result"):
        return self.run_cli("red", "REQ-01", "--expected", expected, ok=ok)

    def ready(self):
        self.baseline()
        self.red()
        self.write(CODE, GOOD)
        self.run_cli("test", "REQ-01")
        self.run_cli("suite")
        self.git("add", "--", ".")

    def done(self):
        self.ready()
        self.status("in Arbeit", "erledigt")
        self.git("add", "--", PLAN)
        self.run_cli("commit")
        return self.commit("completed")

    def status(self, old, new):
        self.write(PLAN, self.read(PLAN).replace("| " + old + " |", "| " + new + " |"))


class Gates(BehaviorCase):
    def test_req_14_contract_red_and_suite_block_correct_entry_points(self):
        self.baseline(contract="ja")
        self.run_cli("check", CODE, ok=False)
        self.assertIn("contract", self.run_cli("step", "S1", ok=False).lower())
        self.run_cli("check", TEST, "prototyp/play.py", PLAN, "docs/tasks.md", "pyproject.toml")
        self.run_cli("check", REQ + "red.json", ok=False)
        self.write(".aios/contracts/REQ-01-result.md", CONTRACT)
        self.run_cli("step", "S1")
        self.run_cli("check", CODE, ok=False)
        self.red(ok=False, expected="unrelated")
        self.assertFalse((self.project / REQ / "red.json").exists())
        self.assertEqual(self.json(REQ + "test.json")["result"], "error")
        self.red()
        self.run_cli("check", CODE)
        red = self.json(REQ + "red.json")
        self.assertEqual(red["step"], "S1")
        self.assertEqual(red["test_files"][TEST], self.git("hash-object", TEST))
        self.red(ok=False, expected="unrelated")
        self.assertEqual(self.json(REQ + "red.json"), red)
        self.run_cli("suite", ok=False)
        self.assertEqual(self.json(SUITE)["result"], "red")
        self.git("add", "--", ".")
        self.run_cli("commit", ok=False)
        self.write(CODE, GOOD)
        self.run_cli("check", CODE)
        self.red(ok=False)
        self.assertEqual(self.json(REQ + "red.json"), red)
        self.run_cli("test", "REQ-01")
        self.run_cli("suite")
        self.git("add", "--", ".")
        self.run_cli("commit")

    def test_req_14_controlled_execution_no_test_bad_names_and_bad_start(self):
        text = self.baseline()
        for test in (TESTS.replace("req_01_", "req_010_"), TESTS.replace("req_01_", "") + "# req_01\n",
                     "import unavailable_module_xyz\n" + TESTS, ""):
            self.write(TEST, test)
            self.red(ok=False)
            self.assertEqual(self.json(REQ + "test.json")["result"], "error")
        self.write(TEST, TESTS)
        self.write(PLAN, text.replace("python3 -m unittest", "absent-command -m unittest"))
        self.red(ok=False)
        self.run_cli("check", CODE, ok=False)
        self.write(PLAN, text.replace(" -k {req_ident}", ""))
        self.write(TEST, TESTS + "    def test_other(self): self.fail('missing result')\n")
        self.red(ok=False)
        self.assertEqual(self.json(REQ + "test.json")["result"], "error")
        self.write(TEST, TESTS + "    def test_req_01_more(self): self.fail('different issue')\n")
        self.red(ok=False)
        self.assertEqual(self.json(REQ + "test.json")["result"], "error")

    def test_req_14_test_run_mutating_input_and_old_red_after_first_code_write(self):
        self.baseline()
        self.write(TEST, TESTS + "        pass\n" + "from pathlib import Path\nPath('unexpected').write_text('x')\n")
        self.assertIn("unexpected", self.red(ok=False))
        self.assertEqual(self.json(REQ + "test.json")["result"], "error")
        self.assertFalse((self.project / REQ / "red.json").exists())
        self.write(TEST, TESTS)
        self.red(ok=False)

    def test_req_15_tenth_2_waiting_in_index_even_without_code(self):
        self.write(CODE, GOOD)
        self.write(TEST, TESTS)
        self.commit("existing code and test")
        self.setup_plan(wait="DEC-01")
        self.git("add", "--", PLAN, NOTES)
        self.write(NOTES, "DEC-01 [entschieden]: Zwei Werte.\n")
        self.run_cli("step", "S1")
        self.run_cli("suite")
        self.git("add", "--", SUITE)
        self.assertIn("DEC-01", self.run_cli("commit", ok=False))
        self.git("add", "--", NOTES)
        self.run_cli("commit")
        self.write(NOTES, "")
        self.run_cli("step", "S1", ok=False)
        self.run_cli("commit")

    def test_req_15_tenth_3_setup_start_and_noncode_completion_require_contract(self):
        self.baseline(req="", kind="Einrichtung", contract="ja")
        self.write(TEST, TESTS.replace("value(), 2", "value(), 1"))
        self.run_cli("step", "S1", ok=False)
        name = ".aios/contracts/S1-setup.md"
        self.write(name, CONTRACT.replace("Anforderungen: REQ-01", "Schritt: S1"))
        self.run_cli("step", "S1")
        self.status("in Arbeit", "erledigt")
        self.run_cli("suite")
        self.git("add", "--", ".")
        self.git("restore", "--staged", "--", name)
        self.run_cli("commit", ok=False)
        self.git("add", "--", name)
        self.run_cli("commit")
        (self.project / name).unlink()
        self.run_cli("suite")
        self.git("add", "--", ".")
        self.assertIn("contract", self.run_cli("commit", ok=False).lower())

    def test_req_15_tenth_1_open_dropped_or_missing_cannot_reset_reopen(self):
        self.done()
        complete = self.read(PLAN)
        for status in ("offen", "entfällt", "missing"):
            intermediate = complete.replace("| erledigt |", "| " + status + " |")
            if status == "missing":
                intermediate = "\n".join(line for line in complete.splitlines() if not line.startswith("| S1 ")) + "\n"
            self.write(PLAN, intermediate)
            self.commit("historical detour")
            self.write(PLAN, complete.replace("| erledigt |", "| in Arbeit |"))
            self.git("add", "--", PLAN)
            self.assertIn("reopen", self.run_cli("commit", ok=False).lower())
            self.run_cli("check", CODE, ok=False)
            self.write(CODE, GOOD + "# extra\n")
            self.write(PLAN, complete)
            self.run_cli("suite")
            self.git("add", "--", ".")
            self.assertIn("reopen", self.run_cli("commit", ok=False).lower())
            self.write(CODE, GOOD)
            self.run_cli("suite")
            self.git("add", "--", ".")
            self.run_cli("commit")
            self.commit("restore done")

    def test_req_15_tenth_4_reopen_staged_is_not_committed(self):
        self.done()
        self.status("erledigt", "in Arbeit")
        for stage in (False, True):
            if stage:
                self.git("add", "--", PLAN)
            report = self.run_cli("handover", ok=False)
            self.assertIn("Wiederöffnung noch nicht committet, kein passender Rot-Beleg",
                          self.read(".aios/belege/uebergabe.md"), report)
            self.run_cli("check", CODE, ok=False)
        self.run_cli("commit")
        oid = self.commit("reopen")
        self.run_cli("check", CODE, ok=False)
        self.write(TEST, TESTS.replace("value(), 2", "value(), 3"))
        self.red()
        self.assertEqual(self.json(REQ + "red.json")["reopen_commit"], oid)
        self.run_cli("check", CODE)

    def test_req_15_tenth_7_anchor_uses_original_configuration_protected_including_closure(self):
        self.ready()
        self.run_cli("commit")
        self.commit("anchor")
        original = self.read(REQ + "red.json")
        self.write(PLAN, self.read(PLAN).replace(" -k {req_ident}", ""))
        self.write(".aios/config.json", '{"aios-coding": {"evidence": ".aios/results"}}')
        (self.project / ".aios/belege").rename(self.project / ".aios/results")
        self.git("add", "--", ".")
        self.run_cli("suite")
        self.git("add", "--", ".")
        self.run_cli("commit")
        self.commit("new paths and test command")
        self.run_cli("check", CODE)
        moved = ".aios/results/REQ-01/red.json"
        self.red(ok=False)
        self.assertEqual(self.read(moved), original)
        self.write(moved, original + "\n")
        self.run_cli("check", CODE, ok=False)
        self.status("in Arbeit", "erledigt")
        self.git("add", "--", ".")
        self.assertIn("anchor", self.run_cli("commit", ok=False).lower())
        self.write(moved, original)
        self.git("add", "--", moved)
        self.run_cli("commit")

    def test_req_15_only_index_commands_suite_and_results_must_match(self):
        self.ready()
        original = self.read(PLAN)
        self.write(PLAN, original.replace(" -s tests", " -s missing"))
        self.run_cli("check", CODE, ok=False)
        self.run_cli("commit")
        self.git("add", "--", PLAN)
        self.write(PLAN, original)
        self.run_cli("check", CODE)
        self.run_cli("commit", ok=False)
        self.git("add", "--", PLAN)
        self.write(REQ + "test.json", "{}")
        self.run_cli("commit", ok=False)
        self.git("add", "--", REQ + "test.json")
        self.run_cli("commit")
        extra = self.write("extra.py", "other")
        self.run_cli("commit", ok=False)
        extra.unlink()
        self.write("prototyp/sample.py", "x")
        self.run_cli("commit")
        self.git("add", "--", "prototyp")
        self.run_cli("commit", ok=False)

    def test_req_15_refactoring_green_predecessor_and_dynamic_test_ids(self):
        self.done()
        text = self.read(PLAN).replace("\n\n### Freigaben", "\n| S2 | Umbau | | Refactoring | nein | | in Arbeit |\n\n### Freigaben")
        self.write(PLAN, text)
        self.run_cli("check", CODE)
        self.write(CODE, GOOD + "# refactor\n")
        self.write(TEST, TESTS.replace("test_req_01_value", "test_new") + "# req_01\n")
        self.run_cli("suite")
        self.git("add", "--", ".")
        self.assertIn("REQ-01", self.run_cli("commit", ok=False))
        self.write(TEST, TESTS.replace("test_req_01_value", "sample") +
                   "setattr(Values, 'test_req_' + '01_again', Values.sample)\n")
        self.run_cli("suite")
        self.git("add", "--", ".")
        self.run_cli("commit")
