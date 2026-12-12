"""Facts about the actual source tree, checked in both languages."""
import hashlib
from pathlib import Path
import sys
import unittest

PACKAGE = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(PACKAGE / "scripts"))
import build_package
import languages


class CoreContract(unittest.TestCase):
    def test_REQ_02_undeclared_file_cannot_enter_the_build(self):
        # Only the isolated copy belongs to this test. Never edit the checkout.
        import tempfile
        import shutil
        from unittest.mock import patch
        with tempfile.TemporaryDirectory() as root:
            copy = Path(root).resolve() / "package"
            for name in ("de", "en", "module", "scripts"):
                if (PACKAGE / name).is_dir():
                    shutil.copytree(PACKAGE / name, copy / name)
            extra = copy / languages.get("de").source / "forgotten.md"
            extra.write_text("undeclared", encoding="utf-8")
            with patch.object(build_package, "PACKAGE", copy):
                with self.assertRaisesRegex(build_package.BuildError, "ndeclared"):
                    build_package.source_snapshot("de")

    def test_REQ_09_no_company_templates_or_prompts(self):
        for lang in languages.LANGUAGES.values():
            root = PACKAGE / lang.source
            texts = [p for p in root.rglob("*") if p.is_file() and p.suffix in
                     (".md", ".py", ".example", ".json", ".html", ".js", ".css")]
            texts += [PACKAGE / "scripts" / p for p in ("setup_profile.py", "check_local_installation.py")]
            self.assertTrue(texts)
            for path in texts:
                words = path.read_text(encoding="utf-8").lower()
                self.assertFalse(any(name in words for name in ("block" + "brain", "plan" + "hat", "botti" + "celli")),
                                 path.relative_to(PACKAGE))

    def test_REQ_09_contribution_to_weekly_review_is_conditional(self):
        for lang, name, write, search in (("de", "wochenreview", "externes-schreiben", "nachrichtensuche"),
                                         ("en", "weekly-review", "external-writes", "message-search")):
            table = languages.get(lang)
            root = PACKAGE / table.source
            review = (root / "skills" / name / "SKILL.md").read_text()
            self.assertTrue("kern/timetracking" in review, name)
            self.assertIn("kern/timetracking", (root / table.references / (write + ".md")).read_text())
            self.assertTrue((root / table.references / (search + ".md")).is_file())

    def test_REQ_01_bilingual_skills_and_exact_license(self):
        for lang in languages.LANGUAGES.values():
            skills = PACKAGE / lang.source / "skills"
            self.assertEqual(len(list(skills.glob("*/SKILL.md"))), 20)
            data = (skills / "humanizer/LICENSE").read_bytes()
            git_object = b"blob %d\0" % len(data) + data
            self.assertEqual(hashlib.sha1(git_object).hexdigest(), "625297fb778f32eb39d3a5b97e3e3b611b7304d6")
            self.assertIn(b"Copyright (c) 2025 Siqi Chen", data)
