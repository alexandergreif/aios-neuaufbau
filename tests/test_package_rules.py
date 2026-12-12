import importlib.util
from pathlib import Path
import sys
import unittest
from unittest.mock import patch


PACKAGE = Path(__file__).resolve().parents[1]


class PackagePolicyTests(unittest.TestCase):
    def load(self, name):
        with patch.object(sys, "path", [str(PACKAGE / "scripts"), *sys.path]):
            spec = importlib.util.spec_from_file_location(name, PACKAGE / "scripts" / f"{name}.py")
            module = importlib.util.module_from_spec(spec)
            spec.loader.exec_module(module)
        return module

    def test_private_paths_and_invalid_names_rejected_by_one_policy(self):
        policy = self.load("package_rules")
        for raw in ("modules/kern/de/secrets/token.txt", "modules/kern/de/credentials/token.txt",
                    "modules/kern/de/journals/action.json", "modules/kern/de/profil.md", ".env",
                    "modules/kern/de/foo/../bar.md", "/modules/kern/de/x.md", "modules/kern/de/x\x00.md"):
            with self.subTest(raw=raw):
                self.assertFalse(policy.allowed_file(raw))
        for raw in ("modules/kern/de/secrets", "modules/kern/de/credentials", "modules/kern/de/journals"):
            self.assertFalse(policy.allowed_directory(raw))

    def test_approved_templates_and_regular_package_are_accepted(self):
        policy = self.load("package_rules")
        builder = self.load("build_package")
        for language in ("de", "en"):
            with self.subTest(language=language):
                self.assertTrue(all(policy.allowed_file(raw, language) for raw in policy.templates(language)))
                self.assertTrue(all(policy.allowed_directory(raw, language) for raw in policy.template_dirs(language)))
        snapshot = builder.source_snapshot()
        contents = builder.package_contents(snapshot)
        for relative in contents:
            if relative.as_posix() != "paket.json":
                self.assertTrue(policy.allowed_file(relative.as_posix()), relative)
        self.assertIn(Path("scripts/package_rules.py"), contents)
        self.assertIn(Path("scripts/languages.py"), contents)

    def test_language_roots_and_legacy_scripts_are_separated(self):
        policy = self.load("package_rules")
        self.assertTrue(policy.allowed_file("modules/kern/en/templates/profile.md", "en"))
        self.assertFalse(policy.allowed_file("modules/kern/en/templates/profile.md", "de"))
        self.assertFalse(policy.allowed_file("modules/kern/de/regeln/kern.md", "en"))
        for raw in ("modules/kern/en/profile.md", "modules/kern/en/paths.json", "modules/kern/en/state/x.json",
                    "modules/kern/en/knowledge/INDEX.md", "modules/kern/en/templates/knowledge/private.md"):
            with self.subTest(raw=raw):
                self.assertFalse(policy.allowed_file(raw, "en"))
        self.assertFalse(policy.allowed_file("scripts/einrichten.py"))
        self.assertTrue(policy.allowed_file("scripts/einrichten.py", legacy_scripts=True))
        self.assertFalse(policy.allowed_file("scripts/other.py", legacy_scripts=True))

    def test_env_example_exception_is_only_for_a_file(self):
        policy = self.load("package_rules")
        for raw in ("modules/kern/de/.env.example/token.txt",
                    "modules/kern/de/konfiguration/.ENV.EXAMPLE/nested/file.md"):
            with self.subTest(raw=raw):
                self.assertFalse(policy.allowed_file(raw))
        self.assertTrue(policy.allowed_file("modules/kern/de/.env.example"))
        self.assertTrue(policy.allowed_file("modules/kern/de/konfiguration/.env.example"))


if __name__ == "__main__":
    unittest.main()
