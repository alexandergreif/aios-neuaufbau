from test_coding_gates import BehaviorCase, CODE, GOOD, PLAN, TEST, TESTS

REPORT = ".aios/belege/uebergabe.md"


class Handover(BehaviorCase):
    def record(self, kind, context, *, author="writer", snapshot=None, ok=True, text="Evidence\n"):
        value = snapshot or self.run_cli("snapshot")
        return self.run_cli("record", kind, "--context", context, "--author", author,
                            "--snapshot", value, "--result", "clean", ok=ok, stdin=text)

    def reports(self, suffix=""):
        self.record("bug-scan", "bug" + suffix)
        self.record("review", "review" + suffix)

    def test_req_16_writer_scope_separation_verbatim_reports_and_reuse(self):
        self.done()
        self.run_cli("handover", ok=False)
        self.record("bug-scan", "writer", ok=False)
        self.record("bug-scan", "one")
        self.record("review", "one", ok=False)
        self.record("review", "two", text="Exact words\n\n## Detail\nNo change.")
        self.assertTrue(self.read(".aios/belege/review.md").endswith("Exact words\n\n## Detail\nNo change."))
        self.run_cli("handover", "--decision", "Bitte S2 entscheiden.")
        text = self.read(REPORT)
        self.assertIn("Letzter geprüfter Schritt: S1", text)
        self.assertIn("Bitte S2 entscheiden.", text)
        self.assertIn("| REQ-01 | grün", text)
        self.run_cli("handover", "--decision", "Bitte S2 entscheiden.")
        self.assertEqual(self.read(REPORT), text)
        self.record("review", "two", ok=False)

    def test_req_16_plan_context_limit_warns_but_does_not_block(self):
        self.done()
        self.reports()
        normal = self.read(PLAN)
        for size in (12000, 12001):
            self.write(PLAN, normal + "\n## Archiv\n" + "x" * (size - len(normal) - len("\n## Archiv\n")))
            self.assertEqual(len(self.read(PLAN)), size)
            self.run_cli("handover")
            self.assertEqual("12.000 Zeichen" in self.read(REPORT), size > 12000)

    def test_req_16_changed_lines_after_review_attributed_to_each_context(self):
        self.done()
        self.write("README.md", "old")
        self.write("stable.md", "same")
        self.reports()
        self.write("README.md", "same path but new text")
        self.write("new.md", "new path")
        self.run_cli("handover")
        def entry(name):
            return next(line for line in self.read(REPORT).splitlines() if name in line)
        self.assertIn("nach Code-Review", entry("README.md"))
        self.assertIn("nach Code-Review", entry("new.md"))
        self.assertNotIn("nach Code-Review", entry("stable.md"))
        self.record("review", "renewed")
        self.run_cli("handover")
        self.assertNotIn("nach Code-Review", entry("README.md"))
        self.assertIn("nach Bug-Scan", entry("README.md"))

    def test_req_16_review_during_doc_change_does_not_certify_later_list(self):
        self.done()
        token = self.run_cli("snapshot")
        self.write("out.md", "added after starting review")
        self.record("review", "one", snapshot=token)
        self.record("bug-scan", "two")
        self.run_cli("handover")
        report = self.read(REPORT)
        self.assertIn("nach der Prüfung", report)
        self.assertIn("nach Code-Review", next(line for line in report.splitlines() if "out.md" in line))

    def test_req_16_reverted_build_change_visible_after_review(self):
        self.done()
        self.reports()
        self.write("package.json", "{}")
        self.commit("manual build")
        (self.project / "package.json").unlink()
        self.commit("revert build")
        self.run_cli("handover")
        events = [line for line in self.read(REPORT).splitlines() if "package.json" in line]
        self.assertEqual(len(events), 2)
        self.assertTrue(all("nach Code-Review" in line for line in events))

    def test_req_16_uncommitted_state_and_requirement_change_invalidate_both(self):
        self.done()
        self.reports()
        snapshot = self.run_cli("snapshot")
        self.write("README.md", "doc added after review")
        self.run_cli("handover")
        self.assertIn("nach der Prüfung", self.read(REPORT))
        self.write(CODE, GOOD + "# new\n")
        self.record("review", "new", snapshot=snapshot, ok=False)
        self.run_cli("handover", ok=False)
        self.assertIn("| REQ-01 | veraltet", self.read(REPORT))
        self.record("review", "new")
        self.run_cli("handover", ok=False)
        self.record("bug-scan", "new-bug")
        self.run_cli("handover")
        self.write(PLAN, self.read(PLAN).replace("liefert zwei", "liefert drei"))
        self.run_cli("handover", ok=False)
        result = self.read(REPORT)
        self.assertIn("liefert zwei", result)
        self.assertIn("liefert drei", result)
        self.assertIn("Bug-Scan: veraltet", result)
        self.assertIn("Code-Review: veraltet", result)
        self.reports("fresh")
        self.run_cli("handover")

    def test_req_16_names_missing_red_error_stale_and_provisional_done(self):
        self.baseline()
        self.run_cli("handover", ok=False)
        self.assertIn("| REQ-01 | veraltet", self.read(REPORT))
        self.red()
        self.run_cli("handover", ok=False)
        self.assertIn("| REQ-01 | rot", self.read(REPORT))
        self.write(TEST, TESTS.replace("test_req_01_value", "test_x") + "# req_01\n")
        self.red(ok=False)
        self.run_cli("handover", ok=False)
        self.assertIn("| REQ-01 | kein Test gefunden", self.read(REPORT))
        self.assertIn("error", self.read(REPORT))
        self.assertIn("Testdateien geändert", self.read(REPORT))
        self.write(TEST, TESTS)
        self.write(CODE, GOOD)
        self.run_cli("test", "REQ-01")
        self.run_cli("suite")
        self.status("in Arbeit", "erledigt")
        self.reports()
        self.run_cli("handover")
        self.assertIn("S1 (vorläufig)", self.read(REPORT))

    def test_req_16_missing_base_always_leaves_a_blocked_interim_report(self):
        self.done()
        self.reports()
        self.write(PLAN, self.read(PLAN).replace(self.base[:7], "0123456"))
        self.run_cli("snapshot", ok=False)
        self.run_cli("handover", ok=False)
        self.assertIn("0123456", self.read(REPORT))
        self.assertIn("gesperrt", self.read(REPORT))

    def test_req_16_changed_flags_result_report_and_fresh_resume_comparator(self):
        self.done()
        self.reports()
        self.write(".aios/belege/review.md", self.read(".aios/belege/review.md").replace("Ergebnis: ohne Befund", "Ergebnis: Befunde"))
        self.run_cli("handover")
        self.assertIn("Code-Review: Befunde", self.read(REPORT))
        self.write(".aios/belege/bug-scan.md", "broken")
        self.run_cli("handover", ok=False)
        self.assertIn("gesperrt", self.read(REPORT))
