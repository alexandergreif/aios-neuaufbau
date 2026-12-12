"""Synthetic, isolated history probes for the handover lists."""

from coding_case import MODULE, ProjectCase
import history
import repository


class HistoryCase(ProjectCase):
    def test_req_16_starting_base_check_before_and_after_first_coding_commit(self):
        self.write("old.md", "old\n")
        old = self.commit("older")
        self.write("new.md", "new\n")
        actual = self.commit("actual")
        plan = self.setup_plan()
        self.write(".aios/PLAN.md", plan.replace(actual[:7], old[:7]))
        for committed in (False, True):
            if committed:
                self.commit("first coding plan")
            head, _ = history.report(repository.Repository(self.project))
            self.assertIn("Basis weicht", "\n".join(head))
            self.assertIn(actual[:7], "\n".join(head))

    def test_req_16_unrelated_base_reports_endpoint_only(self):
        self.write("start.md", "original\n")
        base = self.commit("base")
        self.git("checkout", "--orphan", "new")
        self.write("start.md", "different\n")
        self.commit("new timeline")
        plan = self.setup_plan()
        self.write(".aios/PLAN.md", plan.replace(self.git("rev-parse", "--short", "HEAD"), base[:7]))
        head, lists = history.report(repository.Repository(self.project))
        self.assertIn("Nur Endvergleich", "\n".join(head))
        self.assertIn("start.md", "\n".join(lists))

    def test_req_16_assigned_obeys_one_commit_one_step(self):
        self.setup_plan(kind="Refactoring")
        before = repository.Repository(self.project).work.plan
        done = self.read(".aios/PLAN.md").replace("| in Arbeit |", "| erledigt |")
        self.write(".aios/PLAN.md", done)
        after = repository.Repository(self.project).work.plan
        self.assertEqual(history.assigned(before, after).id, "S1")
        self.assertIsNone(history.assigned(after, after))

    def test_req_16_empty_base_includes_first_commit(self):
        self.setup_plan(kind="Einrichtung")
        self.write("src/first.py", "first\n")
        first = self.commit("initial setup")
        repo = repository.Repository(self.project)
        self.assertEqual(history.route(repo, ""), [first])
        head, lists = history.report(repo)
        self.assertIn("leerer Ausgangsstand", "\n".join(head))
        self.assertIn("src/first.py", "\n".join(lists))

    def test_req_16_english_history_headings(self):
        template = (MODULE / "en/templates/coding.md").read_text()
        template = template.replace("Base:\n", "Base: empty\n")
        template = template.replace("Test command:\n", "Test command: python3 -m unittest\n")
        template = template.replace("Test command per requirement:\n",
                                    "Test command per requirement: python3 -m unittest -k {req_ident}\n")
        template = template.replace("| --- | --- | --- | --- | --- | --- | --- |\n",
                                    "| --- | --- | --- | --- | --- | --- | --- |\n"
                                    "| S1 | Set up | | setup | no | | in progress |\n")
        self.write(".aios/NOTES.md", "# Notes\n")
        self.write(".aios/PLAN.md", template)
        self.write("src/first.py", "first\n")
        self.commit("initial setup")
        head, lists = history.report(repository.Repository(self.project))
        self.assertIn("empty initial state", "\n".join(head))
        self.assertIn("Refactoring and setup", "\n".join(lists))

    def test_req_16_route_uses_second_parent_when_first_misses_base(self):
        self.write("seed.txt", "seed\n")
        base = self.commit("base")
        self.git("checkout", "-qb", "target", base)
        self.write("target.txt", "target\n")
        target = self.commit("target")
        # A merge with unrelated first parent and the base route on its second parent.
        self.git("checkout", "--orphan", "other")
        self.git("rm", "-qrf", ".")
        self.write("other.txt", "other\n")
        other = self.commit("other")
        self.git("merge", "--allow-unrelated-histories", "--no-ff", "-qm", "merge target", target)
        merge = self.git("rev-parse", "HEAD")
        repo = repository.Repository(self.project)
        self.assertEqual(history.route(repo, target), [merge])
        self.assertEqual(history.route(repo, ""), [other, merge])

    def test_req_16_rename_revert_and_index_worktree_survive(self):
        self.write("seed.txt", "seed\n")
        self.commit("base")
        self.setup_plan(kind="Refactoring")
        self.commit("plan")
        self.write("src/old.py", "one\n")
        self.commit("add code")
        self.git("mv", "src/old.py", "src/new.py")
        self.commit("rename code")
        self.write("src/new.py", "two\n")
        self.commit("edit code")
        self.write("src/new.py", "one\n")
        self.commit("revert code")
        self.write(".gitignore", "cache\n")
        self.git("add", ".gitignore")
        self.write("README.md", "work\n")
        head, lists = history.report(repository.Repository(self.project))
        output = "\n".join(head + lists)
        self.assertIn("src/old.py → src/new.py (+0/-0)", output)
        self.assertIn("edit code", output)
        self.assertIn("revert code", output)
        self.assertIn(".gitignore", output)
        self.assertIn("README.md", output)
        self.assertIn("uncommittet: Index", output)
        self.assertIn("uncommittet: Arbeitsbaum", output)


if __name__ == "__main__":
    import unittest
    unittest.main()
