"""The real optional module, including the two client adapters and authoring path."""
import json
import os
import shutil
import subprocess
import sys
import unittest

from test_module_lifecycle import ModuleCase, PACKAGE, snapshot, write_json

MODULE = PACKAGE / "module/aios-coding"
BUILDER = PACKAGE / "module/kern/tools/skill_builder.py"


class Authoring(unittest.TestCase):
    def generate(self, kind, name, description, body):
        return subprocess.run([sys.executable, "-IBS", str(BUILDER), kind, name, description],
                              input=body.encode(), capture_output=True, timeout=10)

    def test_req_11_builder_produces_both_sources_and_rejects_empty_or_injected_input(self):
        for kind in ("skill", "agent"):
            result = self.generate(kind, "fresh-reader", "Read: only.", "Review the changes.\n")
            self.assertEqual(result.returncode, 0, result.stderr)
            self.assertIn(b'name: fresh-reader\ndescription: "Read: only."\n', result.stdout)
            self.assertEqual(b'model_class: inherit' in result.stdout, kind == "agent")
            for bad in (("../invalid", "One.", "Body"), ("x", "Bad\nname: y", "Body"),
                        ("x", "One.", "   "), ("x", "One.", "---\nname: duplicate\n---\nBody")):
                self.assertNotEqual(self.generate(kind, *bad).returncode, 0)

    def test_req_11_builder_recreates_canonical_phase_and_reviewer_byte_for_byte(self):
        for language, folder in (("en", "agents"), ("de", "agenten")):
            for kind, file in (("agent", f"{folder}/reviewer.md"), ("skill", "skills/bug-scan/SKILL.md")):
                data = (MODULE / language / file).read_bytes()
                front, body = data.decode().split("\n---\n", 1)
                fields = dict(line.split(": ", 1) for line in front.splitlines()[1:])
                result = self.generate(kind, fields["name"], json.loads(fields["description"]), body)
                self.assertEqual(result.stdout, data, result.stderr)


class CodingLifecycle(ModuleCase):
    def preserved(self):
        return {key: value for key, value in super().preserved().items()
                if not key.startswith("profile/state/")}

    def test_req_10_add_update_conflict_remove_preserves_core_profile_and_project(self):
        self.source = self.root / "source"
        for directory in ("module", "scripts"):
            shutil.copytree(PACKAGE / directory, self.source / directory)
        self.write_config()
        self.private = self.preserved()
        self.apply("install")
        core = snapshot(self.runtime / "modules/kern")
        self.assertFalse((self.runtime / "modules/aios-coding").exists())
        self.assertTrue((self.home / ".agents/skills/precommit-review/SKILL.md").exists())
        options = ("--module", "aios-coding")
        before = snapshot(self.home)
        self.cli("update", *options)
        self.assertEqual(snapshot(self.home), before)
        self.apply("update", *options)
        self.assertEqual(core, snapshot(self.runtime / "modules/kern"))
        self.assertEqual(self.inventory["commands"]["fde"], "aios-coding")
        self.assertEqual(self.inventory["commands"]["precommit-review"], "kern")
        for client, suffix in ((".codex", "toml"), (".claude", "md")):
            target = self.home / client / ("agents/reviewer." + suffix)
            self.assertEqual(self.inventory["owned"][str(target)]["owner"], "aios-coding")
            initial = target.read_bytes()
            target.write_bytes(initial + b"\n# Local\n")
            for command in ("update", "uninstall"):
                before = snapshot(self.home)
                error = self.apply(command, *options, success=False)
                self.assertIn("reviewer.", error)
                self.assertEqual(snapshot(self.home), before)
            target.write_bytes(initial)
            self.apply("recover", "--adopt-restored", target)
        path = self.source / "module/aios-coding/de/agenten/reviewer.md"
        path.write_bytes(path.read_bytes() + b"\nUpdated.\n")
        self.apply("update", *options)
        self.assertIn(b"Updated.", (self.home / ".codex/agents/reviewer.toml").read_bytes())
        self.assertIn(b"Updated.", (self.home / ".claude/agents/reviewer.md").read_bytes())
        self.apply("uninstall", *options)
        self.assertEqual(core, snapshot(self.runtime / "modules/kern"))
        self.assertNotIn("fde", self.inventory["commands"])
        self.assertFalse((self.runtime / "modules/aios-coding").exists())
        self.assertFalse((self.home / ".codex/agents/reviewer.toml").exists())
        self.assertFalse((self.home / ".claude/agents/reviewer.md").exists())
        self.assertIn("present", self.cli("setup_status", "--json"))

    def check_language(self, language):
        if language == "en":
            self.state = self.profile / "state"
            self.config = self.profile / "paths.json"
            self.write_config()
            data = json.loads(self.config.read_text())
            data["language"] = "en"
            write_json(self.config, data)
            self.private = self.preserved()
        self.apply("install", "--module", "aios-coding")
        for client in (".claude", ".agents"):
            for name in ("fde", "bug-scan"):
                source = MODULE / language / "skills" / name
                actual = snapshot(self.home / client / "skills" / name)
                self.assertEqual(actual, {k: (0o600, v[1]) for k, v in snapshot(source).items()})
        self.assertFalse((self.runtime / "modules/aios-coding" / ("de" if language == "en" else "en")).exists())
        self.assertFalse((self.home / ".codex/hooks.json").exists())
        self.assertFalse((self.home / ".claude/settings.json").exists())
        md = (self.home / ".claude/agents/reviewer.md").read_text()
        header, body = md.split("\n---\n", 1)
        fields = {k: json.loads(v) for k, v in (line.split(": ", 1) for line in header.splitlines()[1:])}
        toml = (self.home / ".codex/agents/reviewer.toml").read_text()
        parsed = {k: json.loads(v) for k, v in (line.split(" = ", 1) for line in toml.splitlines())}
        if sys.version_info >= (3, 11):
            import tomllib
            self.assertEqual(tomllib.loads(toml), parsed)
        self.assertEqual(fields.pop("model"), "inherit")
        self.assertEqual(parsed, dict(fields, developer_instructions=body))
        self.assertEqual(parsed["name"], "reviewer")
        self.assertNotIn("reasoning_effort", toml)
        self.assertNotIn("bug-scan", body.lower())

    def test_req_11_same_reviewer_de(self):
        self.check_language("de")

    def test_req_11_same_reviewer_en(self):
        self.check_language("en")

    def test_req_17_confirmed_hook_targets_update_rollback_disable_remove(self):
        self.apply("install", "--module", "aios-coding")
        edit = ("--module", "aios-coding", "--entry", "hooks/implementation-gate")
        commit = ("--module", "aios-coding", "--entry", "hooks/commit-gate")
        codex = self.home / ".codex/hooks.json"
        claude = self.home / ".claude/settings.json"
        self.assertIn("hooks.json", self.cli("activate", *edit))
        self.assertFalse(codex.exists() or claude.exists())
        self.apply("activate", *edit)
        once = (codex.read_bytes(), claude.read_bytes())
        self.apply("activate", *commit)
        for file in (codex, claude):
            self.assertEqual(self.inventory["owned"][str(file)]["owner"], "aios-coding")
            entries = json.loads(file.read_bytes())["hooks"]["PreToolUse"]
            self.assertEqual(len(entries), 2)
            self.assertIn("Bash", str(entries))
            self.assertIn("implementation_gate.py", str(entries))
            self.assertIn("commit_gate.py", str(entries))
        self.apply("recover", "--rollback")
        self.assertEqual(once, (codex.read_bytes(), claude.read_bytes()))
        self.apply("activate", *commit)
        self.apply("update")
        self.assertTrue(all(self.inventory["activation"]["aios-coding"]["hooks"].values()))
        self.apply("activate", *commit, "--disable")
        self.assertEqual(once, (codex.read_bytes(), claude.read_bytes()))
        self.apply("uninstall", "--module", "aios-coding")
        self.assertFalse(codex.exists() or claude.exists())

    def test_req_17_existing_client_settings_never_merged_or_replaced(self):
        self.apply("install", "--module", "aios-coding")
        foreign = self.home / ".claude/settings.json"
        foreign.write_bytes(b'{"foreign":true}')
        before = snapshot(self.home)
        error = self.apply("activate", "--module", "aios-coding", "--entry",
                           "hooks/implementation-gate", success=False)
        self.assertIn("settings.json", error)
        self.assertEqual(snapshot(self.home), before)

    def test_req_17_start_reports_setup_separately_and_detects_modified_hook(self):
        self.apply("install", "--module", "aios-coding")
        project = self.root / "example"
        project.mkdir()
        env = dict(PATH=os.environ["PATH"], HOME=str(self.home), TMPDIR=str(self.root),
                   GIT_CONFIG_GLOBAL=os.devnull, GIT_CONFIG_NOSYSTEM="1")
        subprocess.run(["git", "init", "-q"], env=env, cwd=project, check=True)
        installed = self.runtime / "modules/aios-coding"

        def start(client, **extra):
            return subprocess.check_output(
                [sys.executable, "-IBS", installed / "scripts/coding.py", "start", "--language", "de",
                 "--client", client, "--inventory", self.state / "bestand.json"],
                cwd=project, env=dict(env, **extra), text=True, timeout=20)

        self.assertIn("nicht vollständig eingerichtet", start("codex"))
        self.apply("activate", "--module", "aios-coding", "--entry", "hooks/implementation-gate")
        self.assertIn("Sperren nicht gesichert", start("claude-code"))
        self.apply("activate", "--module", "aios-coding", "--entry", "hooks/commit-gate")
        for client, tool in (("codex", "apply_patch"), ("claude-code", "Write, Edit")):
            output = start(client)
            self.assertIn("beide eingerichtet", output)
            self.assertIn(tool, output)
            self.assertIn("Wirkung dieser Sitzung ungeprüft", output)
        self.assertIn("ungeprüft", start("codex", CODEX_HOME=str(self.root / "other")))
        hook = installed / "hooks/commit_gate.py"
        hook.write_bytes(hook.read_bytes() + b"\n# modified\n")
        self.assertIn("Sperren nicht gesichert", start("codex"))
        self.assertIn("Sperren nicht gesichert", start("claude-code"))

    def test_req_17_changed_module_requires_reactivation_and_preserves_foreign_client_changes(self):
        self.source = self.root / "source"
        for directory in ("module", "scripts"):
            shutil.copytree(PACKAGE / directory, self.source / directory)
        self.write_config()
        self.private = self.preserved()
        options = ("--module", "aios-coding")
        self.apply("install", *options)
        for name in ("implementation-gate", "commit-gate"):
            self.apply("activate", *options, "--entry", "hooks/" + name)
        file = self.source / "module/aios-coding/hooks/commit_gate.py"
        file.write_bytes(file.read_bytes() + b"\n# updated\n")
        codex = self.home / ".codex/hooks.json"
        claude = self.home / ".claude/settings.json"
        self.apply("update", *options)
        self.assertFalse(any(self.inventory["activation"]["aios-coding"]["hooks"].values()))
        self.assertFalse(codex.exists() or claude.exists())
        self.apply("recover", "--rollback")
        self.assertTrue(codex.exists() and claude.exists())
        codex.write_bytes(codex.read_bytes() + b"\n")
        before = snapshot(self.home)
        for cmd in ("update", "uninstall"):
            self.assertIn("hooks.json", self.apply(cmd, *options, success=False))
            self.assertEqual(before, snapshot(self.home))
