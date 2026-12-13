"""Both native payload shapes, staging boundaries and shell ambiguity."""
import json

from coding_case import MODULE
from test_coding_gates import BehaviorCase, CODE, NOTES, PLAN, REQ, SUITE


class Hooks(BehaviorCase):
    def test_req_12_pending_notes_hold_start_writes_index_and_handover(self):
        self.setup_plan(kind="Einrichtung", req="", wait="DEC-01")
        self.write("tests/test_setup.py", "import unittest\nfrom pathlib import Path\n"
                   "class Test(unittest.TestCase):\n"
                   "    def test_setup(self): self.assertTrue(Path('.aios/PLAN.md').is_file())\n")
        self.write(NOTES, "DEC-01: noch offen\n")
        self.assertIn("DEC-01", self.run_cli("step", "S1", ok=False))
        self.write_hook(False)
        self.run_cli("handover", ok=False)
        self.assertIn("wartet auf DEC-01", self.read(".aios/belege/uebergabe.md"))
        self.run_cli("suite")
        self.git("add", "--", PLAN, NOTES, SUITE, "tests")
        self.write(NOTES, "DEC-01 [entschieden]: CSV\n")
        self.run_cli("step", "S1")
        self.write_hook(True)
        self.assertIn("DEC-01", self.run_cli("commit", ok=False))
        self.git("add", "--", NOTES)
        self.run_cli("commit")
        self.write(NOTES, "DEC-01 [entschieden]: CSV\nDEC-01: noch offen\n")
        self.write_hook(False)
        # Until the conflict is staged, the index still contains a single decision.
        self.run_cli("commit")
        self.git("add", "--", NOTES)
        self.assertIn("DEC-01", self.run_cli("commit", ok=False))

    def test_req_12_handover_names_waiting_steps_that_have_not_started(self):
        more = "| S2 | Später | | Einrichtung | nein | | offen |\n"
        self.setup_plan("offen", kind="Einrichtung", req="", wait="DEC-01", more=more)
        self.write(NOTES, "DEC-01: noch offen\n")
        self.run_cli("handover", ok=False)
        report = self.read(".aios/belege/uebergabe.md")
        self.assertIn("- S1 · Einrichtung · Contract nein · wartet auf DEC-01", report)
        self.assertNotIn("- S2 ", report)
        self.assertIn("Nächster offener Schritt: S2", report)
        self.write(NOTES, "DEC-01 [entschieden]: CSV\n")
        self.run_cli("handover", ok=False)
        report = self.read(".aios/belege/uebergabe.md")
        self.assertNotIn("wartet auf", report)
        self.assertNotIn("- S1 ", report)

    def english_plan(self, status="open", more=""):
        template = (MODULE / "en/templates/coding.md").read_text()
        for key, value in (("Base", "empty"), ("Test command", "python3 -m unittest discover -s tests"),
                           ("Test command per requirement",
                            "python3 -m unittest discover -s tests -k {req_ident}")):
            template = template.replace(key + ":\n", key + ": " + value + "\n")
        for marker, rows in (("Steps", "| DEC-01 | Which shape? |\n"),
                             ("Approvals", f"| S1 | Value | | setup | no | DEC-01 | {status} |\n" + more)):
            template = template.replace("\n\n### " + marker, "\n" + rows + "\n### " + marker)
        self.write(PLAN, template)

    def test_req_12_handover_names_waiting_steps_when_an_older_note_version_is_unreadable(self):
        unreadable = "DEC-01: geklärt für später\n".encode("cp1252")
        languages = {
            "de": (NOTES, ".aios/belege/uebergabe.md", "Sperrpunkt: gesperrt", "wartet auf", "DEC-01: noch offen\n",
                   "DEC-01 [entschieden]: CSV\n", "- S1 · Einrichtung · Contract nein · wartet auf DEC-01",
                   "| S2 | Später | | Einrichtung | nein | | {} |\n", {"open": "offen", "done": "erledigt"}),
            "en": (".aios/NOTES.md", ".aios/evidence/handover.md", "Gate: blocked", "waiting for", "DEC-01: still open\n",
                   "DEC-01 [decided]: CSV\n", "- S1 · setup · Contract no · waiting for DEC-01",
                   "| S2 | Later | | setup | no | | {} |\n", {"open": "open", "done": "done"})}
        cases = (("staged", "open", "open", False), ("committed beside a finished step", "open", "done", True),
                 ("staged, the waiting step is finished", "done", "open", False))
        for language, (notes, target, gate, word, still_open, decided, waits, row, names) in languages.items():
            for label, first, second, commit in cases:
                with self.subTest(language=language, older_version=label):
                    self.setUp()
                    more = row.format(names[second])
                    if language == "de":
                        self.setup_plan(names[first], kind="Einrichtung", req="", wait="DEC-01", more=more)
                    else:
                        self.english_plan(names[first], more)
                    # The complete report first. Its waiting lines are the ones the short report must hold.
                    self.write(notes, still_open)
                    self.run_cli("handover", ok=False)
                    complete = [line for line in self.read(target).splitlines() if word in line]
                    self.assertEqual(complete, [waits])
                    # Not UTF-8. The report reads this version for its history and for the order of finished steps.
                    self.write(notes, unreadable)
                    broken = self.git("hash-object", "--", notes)
                    if commit:
                        self.commit()
                    else:
                        self.git("add", "--", PLAN, notes)
                    # The working copy is valid again and still open.
                    self.write(notes, still_open)
                    if commit:
                        # Only the commit holds the unreadable version. The index is valid again as well.
                        self.git("add", "--", notes)
                        self.assertEqual(self.git("rev-parse", "HEAD:" + notes), broken)
                    self.assertEqual(self.git("rev-parse", ":" + notes) == broken, not commit)
                    self.assertNotEqual(self.git("hash-object", "--", notes), broken)
                    self.assertIn(gate.split(": ")[1], self.run_cli("handover", ok=False))
                    report = self.read(target)
                    self.assertIn(gate, report)
                    self.assertIn("codec can't decode", report)
                    self.assertEqual([line for line in report.splitlines() if word in line], complete)
                    self.assertNotIn("- S2 ", report)
                    # With the decision in the working copy nothing waits. The report stays blocked.
                    self.write(notes, decided)
                    self.run_cli("handover", ok=False)
                    report = self.read(target)
                    self.assertIn(gate, report)
                    self.assertNotIn(word, report)

    def test_req_12_handover_names_waiting_steps_in_english(self):
        self.english_plan()
        self.write(".aios/NOTES.md", "DEC-01: still open\n")
        self.run_cli("handover", ok=False)
        report = self.read(".aios/evidence/handover.md")
        self.assertIn("- S1 · setup · Contract no · waiting for DEC-01", report)
        self.write(".aios/NOTES.md", "DEC-01 [decided]: CSV\n")
        self.run_cli("handover", ok=False)
        self.assertNotIn("waiting for", self.read(".aios/evidence/handover.md"))

    def test_req_17_write_targets_reject_linked_prototypes_and_keep_real_exception(self):
        self.baseline(contract="ja")
        self.write("src/transition.py", "unverified\n")
        link = self.project / "prototyp"
        link.symlink_to("src", target_is_directory=True)
        name = "prototyp/transition.py"
        with self.subTest(tool="check"):
            self.run_cli("check", name, ok=False)
        for tool in ("Write", "Edit"):
            with self.subTest(tool=tool):
                self.hook(tool, {"file_path": name}, False)
        with self.subTest(tool="apply_patch"):
            self.hook("apply_patch", {"command": "*** Begin Patch\n*** Update File: " + name +
                                       "\n@@\n-old\n+new\n*** End Patch"}, False)
        link.unlink()
        self.hook("Write", {"file_path": name}, True)
        self.write(name, "# prototype\n")
        self.hook("Edit", {"file_path": name}, True)
        self.run_cli("check", name)
        (link / "alias.py").symlink_to("../src/transition.py")
        self.hook("Edit", {"file_path": "prototyp/alias.py"}, False)
        self.hook("apply_patch", {"patch": "*** Begin Patch\n*** Update File: " + name +
                                   "\n*** Move to: prototyp/alias.py\n@@\n-old\n+new\n*** End Patch"}, False)

    def test_req_17_write_targets_do_not_collapse_links_before_parent_steps(self):
        self.baseline(contract="ja")
        self.write("src/sub/anchor.py", "example\n")
        self.write("src/prototyp/real.py", "code\n")
        (self.project / "jump").symlink_to("src/sub", target_is_directory=True)
        self.hook("Write", {"file_path": "jump/../prototyp/real.py"}, False)
        self.hook("Write", {"file_path": "../tests/new.py"}, True, cwd=self.project / "src")
        self.hook("Write", {"file_path": "../outside.py"}, False)

    def test_req_17_write_targets_do_not_route_through_hardlinks(self):
        import os
        self.baseline(contract="ja")
        for name in ("tests/alias.py", "prototyp/alias.py"):
            with self.subTest(path=name):
                path = self.project / name
                path.parent.mkdir(exist_ok=True)
                os.link(self.project / CODE, path)
                self.hook("Edit", {"file_path": name}, False)
                self.run_cli("check", name, ok=False)

    def hook(self, name, data, ok, *, cwd=None):
        gate = "commit" if name == "Bash" else "implementation"
        payload = {"cwd": str(cwd or self.project), "tool_name": name, "tool_input": data, "session_id": "test"}
        result = self.run_cli(script=MODULE / "hooks" / (gate + "_gate.py"),
                              stdin=json.dumps(payload), ok=ok)
        if ok:
            self.assertEqual(result, "")
        else:
            self.assertTrue(result)
            self.assertLessEqual(len(result.splitlines()), 15)
        return result

    def write_hook(self, ok):
        self.hook("Write", {"file_path": str(self.project / CODE)}, ok)
        self.hook("Edit", {"file_path": CODE}, ok)
        self.hook("apply_patch", {"command": "*** Begin Patch\n*** Update File: value.py\n@@\n-old\n+new\n*** End Patch"}, ok)

    def test_req_17_unmarked_is_silent_and_each_git_view_enables_modes(self):
        self.write_hook(True)
        self.hook("Bash", {"command": "git commit -am initial"}, True)
        self.write(PLAN, "# Project\n")
        self.write_hook(True)
        self.baseline()
        text = self.read(PLAN)
        self.write_hook(False)
        self.git("add", "--", ".aios")
        self.write(PLAN, "# Project\n")
        self.write_hook(False)
        self.hook("Bash", {"command": "git commit -m staged"}, False)
        self.write(PLAN, text)
        self.commit("activate")
        self.write(PLAN, "# Project\n")
        self.git("add", "--", PLAN)
        self.write_hook(False)
        error = self.hook("Bash", {"command": "git commit -m deactivation"}, False)
        self.assertIn("mode", error)

    def test_req_17_patch_move_multi_path_escape_and_evidence(self):
        self.baseline()
        for filename, ok in (("readme.md", True), ("prototyp/a.py", True), ("source.py", False),
                             (REQ + "red.json", False), ("../outside.py", False)):
            self.hook("Write", {"file_path": filename}, ok)
        for text in ("*** Update File: notes.md\n*** Move to: value.py\n@@\n-a\n+b",
                     "*** Add File: tests/demo\n+test\n*** Delete File: value.py",
                     "*** Add File: ../escape\n+bad", "*** Unknown: demo"):
            self.hook("apply_patch", {"command": "*** Begin Patch\n" + text + "\n*** End Patch"}, False)
        self.hook("NotebookEdit", {"notebook_path": "note.ipynb"}, False)
        self.red()
        self.write_hook(True)
        self.hook("Write", {"file_path": REQ + "test.json"}, False)

    def test_req_17_direct_calls_commit_and_merge_constraints(self):
        self.ready()
        for command in ("git commit -m 'checked state'", "git commit --message=ok", "/usr/bin/git commit -q -m ok",
                        "git merge --no-ff --no-commit topic", "git merge --abort", "git status", "echo 'git commit'"):
            self.hook("Bash", {"command": command}, True)
        for command in ("git commit -am shortcut", "git commit --amend", "git commit path", "git commit --only file",
                        "git commit -m a -- path", "git commit --interactive", "git commit --no-verify",
                        "git add . && git commit -m unverified", "cd tests && git commit", "git merge --ff-only topic",
                        "git merge --no-commit topic", "git merge --no-ff topic", "git merge --continue",
                        "git merge --no-ff --no-commit --commit topic", "git -C . commit -a", "git pull origin main",
                        "GIT_INDEX_FILE=elsewhere git commit", "git -c foo.bar=a commit -a"):
            self.hook("Bash", {"command": command}, False)
        self.write("untracked.py", "changed")
        self.hook("Bash", {"command": "git commit -m stale"}, False)
        self.hook("Bash", {"command": "git -C . commit -m stale"}, False)

    def test_req_17_implementation_uses_committed_config_even_if_another_is_staged(self):
        self.baseline()
        self.write(".aios/config.json", '{"aios-coding": {"paths": {"docs": ["value.py"]}}}')
        self.git("add", "--", ".aios/config.json")
        self.write_hook(False)
        self.hook("Write", {"file_path": "docs/unchanged.md"}, True)

    def test_req_17_ambiguous_expansion_and_subdirectory_calls(self):
        self.ready()
        for command in ("git commit -m $words", "git merge --no-commit --no-ff $branch",
                        "git merge --no-commit --no-ff topic*", "git -C . commit -m *",
                        "git commit -m title && git status", "git commit -m title\nother",
                        "git commit -m title >out", "git commit --message=hi --include ./a"):
            with self.subTest(command=command):
                self.hook("Bash", {"command": command}, False)
        self.hook("Bash", {"command": "git -C tests commit -m ok"}, True)
        self.write("new.py", "changed")
        self.hook("Bash", {"command": "git -C tests commit -m stale"}, False)
        self.hook("Bash", {"command": "git -Ctests commit -m stale"}, False)

    def test_req_17_unknown_shell_payload_only_blocks_in_marked_projects(self):
        self.hook("Bash", {"unknown": "probe"}, True)
        self.baseline()
        self.hook("Bash", {"unknown": "probe"}, False)
        self.hook("Bash", {"command": ""}, False)

    def test_req_17_scope_git_search_is_not_a_commit(self):
        self.baseline()
        for command in ("git log --oneline | grep commit", "git status && echo merge",
                        "git --no-pager log --grep commit", "git log --oneline | grep pull",
                        "echo git commit", "printf '%s' git merge", "grep git commit", "ls git pull",
                        "git log --grep git commit", "git status && echo git commit",
                        "printf '%s' git commit | grep commit", "echo git commit\necho git merge"):
            with self.subTest(command=command):
                self.hook("Bash", {"command": command}, True)
        for command in ("git status && git commit -a", "git log | git merge topic",
                        "git -C .. commit --dry-run ; git commit -a",
                        "echo git commit && git commit -a", "echo text\ngit commit -a",
                        "echo $(git commit -a)", "command -- git commit -a", "env git commit -a",
                        "if true; then git commit -a; fi", "2>/dev/null git commit -a",
                        "git --no-pager commit -am message"):
            with self.subTest(command=command):
                self.hook("Bash", {"command": command}, False)

    def test_req_17_scope_no_hook_errors_for_unmarked_git_directory_options(self):
        for command in ('git -C "$PWD" commit -m test', "git -C missing commit -m test"):
            with self.subTest(command=command):
                self.hook("Bash", {"command": command}, True)
        self.baseline()
        for command in ('git -C "$PWD" commit -m test', "git -C missing commit -m test"):
            with self.subTest(command=command):
                self.hook("Bash", {"command": command}, False)

    def test_req_17_scope_direct_git_literal_with_shell_quoting(self):
        self.baseline()
        for command in ("g'it' commit -am message", r"g\it commit -a", "g'it' merge topic",
                        "g\\\nit commit -a", "git c'om'mit -a"):
            with self.subTest(command=command):
                self.hook("Bash", {"command": command}, False)
