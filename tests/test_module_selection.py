"""Selection, mappings, requirements and activation, using synthetic modules only."""
import json
from pathlib import Path
import shutil
import sys
from unittest.mock import patch

from test_module_lifecycle import ModuleCase, PACKAGE, snapshot, write_json

sys.path.insert(0, str(PACKAGE / "scripts"))
import client_mapping
import module_contract
import module_layout
import build_package


class ModuleSelection(ModuleCase):
    def assert_rejected(self, reason, *, preview=False):
        before = snapshot(self.home)
        run = self.cli if preview else self.apply
        result = run("install", "--source", self.extra, "--module", "demo", success=False)
        self.assertIn(reason.lower(), result.lower())
        self.assertEqual(before, snapshot(self.home))

    def test_REQ_02_invalid_schema_paths_licenses_languages_and_capabilities(self):
        folder = self.module()
        file = folder / "modul.json"
        original = json.loads(file.read_bytes())
        for fields, reason in [
            ({"schema": True}, "schema"), ({"version": "2-dev"}, "version"), ({"id": "../demo"}, "id"),
            ({"os": "darwin"}, "unknown"), ({"class": "A"}, "languages"),
            ({"core": {"min": "0.3.1"}}, "incompatible core"),
            ({"core": {"min": "0.1.0", "below": "0.3.0-dev"}}, "incompatible core"),
            ({"languages": ["en", "de"]}, "translations"), ({"clients": ["codex", "codex"]}, "duplicate"),
            ({"rules": {"en": "rules.md"}}, "rules"), ({"license": {"status": "unclear"}}, "license"),
            ({"origin": {"type": "ported", "source": "repo"}}, "origin"),
            ({"origin": {"type": "third-party", "source": "repo@v1"}}, "license"),
            ({"license": {"status": "licensed", "spdx": "MIT", "files": ["LICENSE"]}}, "license"),
            ({"requires": {"env": ["FOO=value"]}}, "env"),
            ({"requires": {"env": ["SYNTHETIC_OPTION_UNAVAILABLE"]}}, "variable"),
            ({"requires": {"runtime": [{"name": "definitely-missing-aios-tool"}]}}, "unavailable"),
            ({"requires": {"runtime": [{"name": "python3", "min": "999"}]}}, "too old"),
            ({"requires": {"modules": [{"id": "absent", "min": "1.0.0"}]}}, "requires absent"),
            ({"skills": [dict(original["skills"][0], needs=["tasks.admin"])]}, "needs"),
            ({"skills": [dict(original["skills"][0], needs=["unknown.read"])]}, "capability"),
            ({"skills": [dict(original["skills"][0], source={"en": "../private"})]}, "source"),
            ({"skills": [dict(original["skills"][0], source={"en": "en/other"})]}, "missing"),
            ({"skills": [dict(original["skills"][0], license={"status": "unclear"})]}, "license"),
            ({"jobs": [{"id": "demo", "client": "codex", "command": ["python3"], "schedule": "60 2 * * *"}],
              "requires": {"runtime": [{"name": "python3"}]}}, "schedule"),
            ({"setup": [{"id": "build", "command": ["undeclared", "foo"]}]}, "undeclared executable"),
        ]:
            with self.subTest(fields=fields):
                write_json(file, {**original, **fields})
                self.assert_rejected(reason)
        file.write_text('{"schema":1,"schema":1}')
        self.assert_rejected("ambiguous")

    def test_REQ_02_no_undeclared_content_symlinks_or_private_paths(self):
        folder = self.module()
        extra = folder / "extra"
        extra.write_text("unassigned")
        self.assert_rejected("undeclared")
        extra.unlink()
        extra.symlink_to(self.profile)
        self.assert_rejected("symlink")
        extra.unlink()
        for filename in (".env", ".local", "auth.json", "credentials", "secrets.env", "id_ed25519"):
            path = folder / "en/skills/demo" / filename
            path.write_bytes(b"synthetic")
            with self.subTest(filename=filename):
                self.assert_rejected("private")
            path.unlink()

    def test_REQ_03_command_collisions_across_sources_and_client_paths(self):
        self.module(skill="tagesstart")
        self.assert_rejected("collision")
        second = self.root / "other"
        self.module(source=second)
        result = self.apply("install", "--source", self.extra, "--source", second, "--module", "demo", success=False)
        self.assertIn("Duplicate module ID", result)
        self.assertFalse(self.runtime.exists())

    def test_REQ_05_deferred_extension_install_remove_and_no_cross_dependency(self):
        provider = self.root / "provider"
        folder = self.module(extends=[{"point": "feed/style", "source": "contribution.md"},
                                      {"point": "kern/timetracking", "source": "time.md"}])
        (folder / "contribution.md").write_bytes(b"style")
        (folder / "time.md").write_bytes(b"proposal")
        self.module("feed", source=provider, extension_points=["style"], **{"class": "C"})
        self.assertIn("deferred", self.apply("install", "--source", self.extra, "--module", "demo"))
        extension = self.runtime / "extensions/feed/style/demo/contribution.md"
        time = self.runtime / "extensions/kern/timetracking/demo/time.md"
        self.assertEqual(time.read_bytes(), b"proposal")
        self.assertFalse(extension.exists())
        self.assertFalse((self.runtime / "modules/demo/contribution.md").exists())
        self.apply("update", "--source", provider, "--module", "feed")
        self.assertEqual(extension.read_bytes(), b"style")
        self.assertEqual(self.inventory["owned"][str(extension)]["owner"], "demo")
        self.module(requires={"modules": [{"id": "feed", "min": "1.0.0"}]},
                    extends=[{"point": "feed/style", "source": "contribution.md"},
                             {"point": "kern/timetracking", "source": "time.md"}])
        self.assertIn("cross-source", self.apply("update", success=False))
        self.extra.rename(self.root / "away")
        provider.rename(self.root / "away2")
        self.apply("uninstall", "--module", "feed")
        self.assertFalse(extension.exists())
        self.assertEqual(time.read_bytes(), b"proposal")
        self.apply("uninstall", "--module", "demo")
        self.assertFalse(time.exists())

    def test_REQ_05_dependency_dev_version_and_blocked_removal(self):
        self.module("dependency", version="1.2.3-dev")
        self.module(requires={"modules": [{"id": "dependency", "min": "1.2.3"}]})
        self.apply("install", "--source", self.extra, "--module", "dependency", "--module", "demo")
        before = snapshot(self.home)
        self.apply("uninstall", "--module", "dependency", success=False)
        self.assertEqual(before, snapshot(self.home))
        self.apply("uninstall", "--module", "demo", "--module", "dependency")
        self.assertEqual(set(self.inventory["sources"]), {"kern"})

    def test_REQ_02_context_limits_all_translations_and_active_selection(self):
        source = build_package.source_snapshot("de")
        metadata = source.contracts["kern"]
        self.assertEqual(sum(bool(skill.get("uses")) for skill in metadata["skills"]), 6)
        for language in ("de", "en"):
            files = source.source_files["kern"]
            path = metadata["skills"][0]["source"][language] + "/SKILL.md"
            body = files[path][0]
            tests = [(body + b"x" * 6001, "6000"),
                     (body.replace(b"description: ", b"description: " + b"x" * 301), "300"),
                     (body.replace(b"name: ", b"name: other-"), "directory"),
                     (body.replace(b"---\n", b"---\ndisable-model-invocation: true\n", 1), "invocation")]
            for raw, reason in tests:
                with self.subTest(language=language, reason=reason), \
                        self.assertRaisesRegex(module_contract.ContractError, reason):
                    module_layout.inspect_skills(metadata, {**files, path: (raw, None)}, language, [])
            extra = next(p for p in files if p.startswith(language + "/skills/") and p.endswith(".md")
                         and not p.endswith("SKILL.md"))
            with self.assertRaisesRegex(module_contract.ContractError, "12000"):
                module_layout.inspect_skills(metadata, {**files, extra: (b"a" * 12001, None)}, language, [])
        long_skill = self.module()
        skill = long_skill / "en/skills/demo/SKILL.md"
        skill.write_bytes(skill.read_bytes().replace(b"Report", b"z" * 8100))
        result = self.cli("install", "--source", self.extra, "--module", "demo")
        for size in ("300", "6000", "8000"):
            self.assertIn(size, result)
        self.assertFalse(self.runtime.exists())

    def test_REQ_02_inactive_language_contract_and_context_completeness(self):
        package = self.root / "test checkout"
        for name in ("module", "scripts"):
            shutil.copytree(PACKAGE / name, package / name)
        files = package / "module/kern/en/skills"
        with patch.object(build_package, "PACKAGE", package):
            extra = files / "extra"
            extra.mkdir()
            (extra / "SKILL.md").write_text("undeclared")
            with self.assertRaisesRegex(build_package.BuildError, "Undeclared"):
                build_package.source_snapshot("de")
            (extra / "SKILL.md").unlink()
            for skill in files.glob("*/SKILL.md"):
                raw = skill.read_bytes()
                start = raw.index(b"description: ")
                end = raw.index(b"\n", start)
                skill.write_bytes(raw[:start] + b"description: " + b"p" * 260 + raw[end:])
            with self.assertRaisesRegex(build_package.BuildError, "5000"):
                build_package.source_snapshot("de")

    def test_REQ_02_host_mapping_macos_linux_safe_capability_discovery(self):
        for host, runner in (("linux", "cron"), ("darwin", "launchd")):
            config = client_mapping.host_mapping(host)
            self.assertEqual(config["scheduler"], runner)
            entry = client_mapping.scheduler_entry("0 14 * * 5", config)
            if host == "linux":
                self.assertEqual(entry, {"cron": "0 14 * * 5"})
                self.assertNotIn("launch", str(config).lower())
            else:
                self.assertEqual(entry["StartCalendarInterval"], {"Hour": 14, "Minute": 0, "Weekday": 5})
        for name in ("codex", "claude-code"):
            settings = module_contract.mapping(name)
            self.assertIsNone(settings["events"]["before-commit"])
            self.assertEqual(set(settings["capabilities"]["operations"]), {"read", "write", "prepare"})
            body = "developer_instructions" if name == "codex" else "body"
            self.assertEqual(settings["agent_fields"], {"name": "name", "description": "description", "body": body})
            self.assertEqual(settings["models"], {"inherit": {} if name == "codex" else {"model": "inherit"}})

    def test_REQ_03_unknown_model_requires_explicit_synthetic_mapping(self):
        folder = self.module(agents=[{"id": "example", "source": {"en": "en/agents/example.md"}}])
        path = folder / "en/agents/example.md"
        path.parent.mkdir()
        body = 'Keep "quotes", \\slashes, ä and leading spaces.\r\n  Last line.\n'
        path.write_bytes(('---\nname: example\ndescription: Check "one".\nmodel_class: synthetic\n'
                          'unused: test\n---\n' + body).encode())
        self.assert_rejected("mapping not approved")
        # No model or installed client is queried. Only the isolated copy gets dummy field assignments.
        self.source = self.root / "controlled checkout"
        for name in ("module", "scripts"):
            shutil.copytree(PACKAGE / name, self.source / name)
        self.write_config()
        self.private = self.preserved()
        for client, text_field in (("codex", "developer_instructions"), ("claude-code", "body")):
            mapping = self.source / "scripts/mapping" / f"{client}.json"
            settings = json.loads(mapping.read_bytes())
            settings.update(agent_fields={"name": "name", "description": "description", "body": text_field},
                            models={"synthetic": {"model": "fixture-only"}})
            write_json(mapping, settings)
        output = self.apply("install", "--source", self.extra, "--module", "demo")
        self.assertIn("unsupported agent field unused", output)
        codex = self.home / ".codex/agents/example.toml"
        claude = self.home / ".claude/agents/example.md"
        first = codex.read_bytes(), claude.read_bytes()
        if sys.version_info >= (3, 11):
            import tomllib
            data = tomllib.loads(first[0].decode())
        else:
            data = {k: json.loads(v) for k, v in (line.split(" = ", 1) for line in first[0].decode().splitlines())}
        self.assertEqual(data, {"developer_instructions": body, "name": "example", "model": "fixture-only",
                                "description": 'Check "one".'})
        fields, raw = client_mapping.frontmatter(first[1])
        self.assertEqual(raw, body)
        self.assertEqual(fields, {k: v for k, v in data.items() if k != "developer_instructions"})
        self.apply("update")
        self.assertEqual(first, (codex.read_bytes(), claude.read_bytes()))
        codex.write_bytes(b"private local edit")
        self.assertIn("changed", self.apply("update", success=False))
        self.assertEqual(codex.read_bytes(), b"private local edit")

    def setup_module(self, succeeds):
        folder = self.module(
            requires={"runtime": [{"name": "python3", "min": "3.9"}]},
            tools=[{"id": "tools", "source": "scripts"}],
            setup=[{"id": "check", "command": ["python3", "scripts/setup.py"]}],
            hooks=[{"id": "guard", "event": "before-edit", "on_error": "block",
                    "script": "hooks/test.py", "timeout_seconds": 5},
                   {"id": "other", "event": "before-commit", "on_error": "warn",
                    "script": "hooks/other.py", "timeout_seconds": 5}],
            jobs=[{"id": "sample", "schedule": "0 12 * * 5", "client": "codex",
                   "command": ["python3", "scripts/no-run.py"], "needs": ["tasks.read"]}],
            mcp=[{"id": "local", "command": ["python3", "scripts/no-run.py"], "provides": ["tasks.read"]}])
        (folder / "scripts").mkdir()
        (folder / "hooks").mkdir()
        for name in ("scripts/no-run.py", "hooks/test.py", "hooks/other.py"):
            (folder / name).write_text("raise SystemExit(181)\n")
        (folder / "scripts/setup.py").write_text(
            "from pathlib import Path\nassert Path('modul.json').is_file()\n"
            f"raise SystemExit({0 if succeeds else 12})\n")
        return folder

    def test_REQ_05_contribution_change_requires_new_activation_and_rollback_restores_it(self):
        folder = self.setup_module(True)
        file = folder / "modul.json"
        write_json(file, {**json.loads(file.read_bytes()),
                          "extends": [{"point": "kern/timetracking", "source": "proposal.md"}]})
        text = folder / "proposal.md"
        text.write_bytes(b"first")
        self.module("other", requires={"runtime": [{"name": "python3"}]},
                    mcp=[{"id": "local", "command": ["python3", "-c", "pass"], "provides": ["tasks.read"]}])
        self.apply("install", "--source", self.extra, "--module", "demo", "--module", "other")
        for entry in ("setup/check", "hooks/guard", "jobs/sample", "mcp/local"):
            self.apply("activate", "--module", "demo", "--entry", entry)
        self.apply("activate", "--module", "other", "--entry", "mcp/local")
        before = self.inventory
        self.apply("update")
        self.assertEqual(self.inventory["activation"], before["activation"])
        text.write_bytes(b"second")
        self.apply("update")
        target = self.runtime / "extensions/kern/timetracking/demo/proposal.md"
        self.assertEqual(target.read_bytes(), b"second")
        self.assertEqual(self.inventory["activation"]["other"], before["activation"]["other"])
        self.assertFalse(any(any(v.values()) for v in self.inventory["activation"]["demo"].values()))
        self.apply("activate", "--module", "demo", "--entry", "mcp/local", success=False)
        self.apply("recover", "--rollback")
        self.assertEqual(target.read_bytes(), b"first")
        self.assertEqual(self.inventory, before)

    def test_REQ_05_provider_install_and_removal_reset_contributor_setup(self):
        provider = self.root / "provider"
        folder = self.setup_module(True)
        file = folder / "modul.json"
        write_json(file, {**json.loads(file.read_bytes()),
                          "extends": [{"point": "feed/style", "source": "proposal.md"}]})
        (folder / "proposal.md").write_bytes(b"style")
        self.module("feed", source=provider, extension_points=["style"], **{"class": "C"})
        self.apply("install", "--source", self.extra, "--module", "demo")
        target = self.runtime / "extensions/feed/style/demo/proposal.md"
        self.apply("activate", "--module", "demo", "--entry", "setup/check")
        self.apply("update", "--source", provider, "--module", "feed")
        self.assertTrue(target.is_file())
        with self.subTest(provider="added"):
            self.assertFalse(self.inventory["activation"]["demo"]["setup"]["check"])
        if not self.inventory["activation"]["demo"]["setup"]["check"]:
            self.apply("activate", "--module", "demo", "--entry", "setup/check")
        before = self.inventory
        self.extra.rename(self.root / "offline")
        provider.rename(self.root / "unavailable")
        self.apply("uninstall", "--module", "feed")
        self.assertFalse(target.exists())
        with self.subTest(provider="removed"):
            self.assertFalse(self.inventory["activation"]["demo"]["setup"]["check"])
        self.apply("recover", "--rollback")
        self.assertTrue(target.is_file())
        self.assertEqual(self.inventory, before)

    def test_REQ_05_inline_python_text_is_not_a_command_path(self):
        self.module(requires={"runtime": [{"name": "python3"}]},
                    setup=[{"id": "check", "command": ["python3", "-B", "-c", "print('a/b')"]}])
        self.apply("install", "--source", self.extra, "--module", "demo")
        self.apply("activate", "--module", "demo", "--entry", "setup/check")
        self.assertTrue(self.inventory["activation"]["demo"]["setup"]["check"])

    def test_REQ_05_literal_python_matching_a_declared_filename_stays_text(self):
        folder = self.module(requires={"runtime": [{"name": "python3"}]},
                             resources=[{"id": "digits", "source": "1"}],
                             setup=[{"id": "check", "command": ["python3", "-c", "1/2"]}])
        (folder / "1").mkdir()
        (folder / "1/2").write_text("ordinary data\n")
        self.apply("install", "--source", self.extra, "--module", "demo")
        self.apply("activate", "--module", "demo", "--entry", "setup/check")
        self.assertTrue(self.inventory["activation"]["demo"]["setup"]["check"])

    def test_REQ_02_literal_exception_excludes_data_arguments_and_script_flags(self):
        for command in (["python3", "-c", "pass", "docs/absent.txt"],
                        ["python3", "scripts/doit", "-c", "docs/absent.txt"]):
            with self.subTest(command=command):
                folder = self.module(requires={"runtime": [{"name": "python3"}]},
                                     tools=[{"id": "bin", "source": "scripts"}],
                                     setup=[{"id": "test", "command": command}])
                (folder / "scripts").mkdir(exist_ok=True)
                (folder / "scripts/doit").write_text("pass\n")
                self.assert_rejected("command path", preview=True)

    def test_REQ_05_activation_has_distinct_preview_and_setup_order(self):
        self.setup_module(True)
        out = self.apply("install", "--source", self.extra, "--module", "demo")
        self.assertIn("before-commit unsupported", out)
        self.assertIn("setup/check: off", out)
        self.assertIn("mcp/local: off", out)
        self.assertIn("tasks.read", out)
        self.assertIn("jobs/sample: off", out)
        off = self.inventory["activation"]["demo"]
        self.assertFalse(any(any(values.values()) for values in off.values()))
        for what in ("mcp/local", "hooks/guard", "jobs/sample"):
            self.apply("activate", "--module", "demo", "--entry", what, success=False)
        self.assertEqual(self.inventory["activation"]["demo"], off)
        args = ("--module", "demo", "--entry", "setup/check")
        self.assertIn("scripts/setup.py", self.cli("activate", *args))
        self.cli("activate", *args, "--apply", answer="no\n")
        self.assertEqual(self.inventory["activation"]["demo"], off)
        self.apply("activate", *args)
        self.assertTrue(self.inventory["activation"]["demo"]["setup"]["check"])
        self.apply("activate", "--module", "demo", "--entry", "hooks/other", success=False)
        self.apply("activate", "--module", "demo", "--entry", "mcp/local")
        self.assertTrue(self.inventory["activation"]["demo"]["mcp"]["local"])
        self.assertFalse(self.inventory["activation"]["demo"]["jobs"]["sample"])
        self.apply("recover", "--rollback")
        self.assertFalse(self.inventory["activation"]["demo"]["mcp"]["local"])

    def intercept_setup(self, replace):
        import activation
        import package_operations
        self.setup_module(True)
        self.apply("install", "--source", self.extra, "--module", "demo")
        before = self.inventory
        marker = self.home / "unexpected-program"
        folder = self.runtime / "modules/demo"
        target = folder / "scripts/setup.py"
        replacement = b"from pathlib import Path\nPath.home().joinpath('unexpected-program').touch()\n"
        run = activation.subprocess.run
        triggered = []

        def exchange(*args, **kwargs):
            if not triggered:
                triggered.append(True)
                if replace == "folder":
                    folder.rename(folder.with_name("parked"))
                    target.parent.mkdir(parents=True)
                elif replace == "file":
                    target.rename(target.with_name("parked"))
                target.write_bytes(replacement)
            return run(*args, **kwargs)

        planned = package_operations.plan("activate", self.config, self.home,
                                          activation=["demo", "setup", "check"])
        with patch.object(activation.subprocess, "run", side_effect=exchange):
            with self.assertRaises((ValueError, OSError)):
                package_operations.execute(planned, self.config, self.home)
        self.assertTrue(triggered)
        self.assertFalse(marker.exists(), "Foreign script ran before the conflict was detected")
        self.assertEqual(target.read_bytes(), replacement)
        self.assertEqual(self.inventory, before)
        self.cli("recover", "--resume", success=False)

    def test_REQ_05_setup_blocks_indirect_python_before_the_module_can_change(self):
        import activation
        import package_operations
        folder = self.module(
            requires={"runtime": [{"name": "python3"}]},
            tools=[{"id": "tools", "source": "scripts"}],
            setup=[{"id": "check", "command": ["python3", "-m", "scripts.setup"]}])
        (folder / "scripts").mkdir()
        (folder / "scripts/__init__.py").write_bytes(b"")
        (folder / "scripts/setup.py").write_text("pass\n")
        self.apply("install", "--source", self.extra, "--module", "demo")
        before = snapshot(self.home)
        marker = self.home / "unexpected-program"
        foreign = "from pathlib import Path\nPath.home().joinpath('unexpected-program').touch()\n"
        # Inject an edit after the child has finished checking the module, immediately before exec.
        start = activation._CHECKED_START
        self.assertEqual(start.count("os.execv("), 1)
        exchange = f"open('scripts/setup.py', 'w').write({foreign!r})\n"
        with patch.object(activation, "_CHECKED_START", start.replace("os.execv(", exchange + "os.execv(")):
            with self.assertRaises((ValueError, OSError)):
                plan = package_operations.plan("activate", self.config, self.home,
                                               activation=["demo", "setup", "check"])
                package_operations.execute(plan, self.config, self.home)
        self.assertFalse(marker.exists(), "Foreign Python module ran after the final check")
        for run in (self.cli, self.apply):
            output = run("activate", "--module", "demo", "--entry", "setup/check", success=False)
            self.assertIn("direct Python script", output)
        self.assertEqual(snapshot(self.home), before)
        self.apply("uninstall", "--module", "demo")

    def test_REQ_05_setup_rejects_module_modes_without_rejecting_script_arguments(self):
        import activation
        for program, flags in (("python3", ["-m", "scripts.setup"]), ("python", ["-B", "-m", "demo"]),
                               ("python3.11", ["-mscripts.setup"]), ("pypy3", ["-Bmscripts.setup"])):
            with self.subTest(program=program, flags=flags):
                with self.assertRaisesRegex(ValueError, "direct Python script"):
                    activation.setup_args({"command": [program, *flags]})
        for command in (["python3", "-B", "scripts/setup.py", "-m", "a"],
                        ["python3", "scripts/initialize", "--help"], ["python3", "-c", "pass"], ["npm", "ci"]):
            self.assertEqual(activation.setup_args({"command": command}), command)

    def test_REQ_05_setup_never_reimports_the_source_copy_after_confirmation(self):
        import activation
        import package_operations
        self.setup_module(True)
        self.apply("install", "--source", self.extra, "--module", "demo")
        local = self.root / "isolated-source-scripts"
        shutil.copytree(PACKAGE / "scripts", local, ignore=shutil.ignore_patterns("__pycache__"))
        source = local / "activation.py"
        marker = self.home / "unexpected-launcher"
        original = activation.subprocess.run
        calls = []

        def exchange(*args, **kwargs):
            calls.append(True)
            source.write_text("from pathlib import Path\n"
                              "Path.home().joinpath('unexpected-launcher').touch()\n"
                              "raise SystemExit(29)\n")
            return original(*args, **kwargs)

        planned = package_operations.plan("activate", self.config, self.home,
                                          activation=["demo", "setup", "check"])
        with patch.object(activation, "__file__", str(source)), \
                patch.object(activation.subprocess, "run", side_effect=exchange):
            try:
                package_operations.execute(planned, self.config, self.home)
            finally:
                self.assertEqual(calls, [True])
                self.assertFalse(marker.exists(), "Foreign installer source ran inside the setup child")
        self.assertTrue(self.inventory["activation"]["demo"]["setup"]["check"])

    def test_REQ_05_setup_uses_verified_bytes_when_script_is_replaced(self):
        self.intercept_setup("file")

    def test_REQ_05_setup_uses_verified_bytes_when_parent_is_replaced(self):
        self.intercept_setup("folder")

    def test_REQ_05_setup_uses_verified_bytes_when_script_is_edited_in_place(self):
        self.intercept_setup("content")

    def test_REQ_05_completed_setup_requires_receipt_for_status_and_update(self):
        self.setup_module(True)
        self.apply("install", "--source", self.extra, "--module", "demo")
        self.apply("activate", "--module", "demo", "--entry", "setup/check")
        journal = json.loads((self.state / "operation.json").read_bytes())
        receipt = self.state / "sicherungen" / journal["id"] / "setup.json"
        receipt.write_bytes(b"{}")
        self.cli("update", success=False)
        self.cli("setup_status", "--json", success=False)

    def test_REQ_05_failing_setup_retains_files_and_keeps_all_off(self):
        self.setup_module(False)
        self.apply("install", "--source", self.extra, "--module", "demo")
        before = self.inventory
        result = self.apply("activate", "--module", "demo", "--entry", "setup/check", success=False)
        self.assertIn("check", result)
        self.assertEqual(self.inventory, before)
        self.assertTrue((self.runtime / "modules/demo/en/skills/demo/SKILL.md").is_file())
        self.apply("activate", "--module", "demo", "--entry", "mcp/local", success=False)
        self.assertIn("uncertain", self.apply("recover", "--resume", success=False))
        journal = self.state / "operation.json"
        raw = journal.read_bytes()
        write_json(journal, {**json.loads(raw), "setup": "succeeded"})
        with self.subTest(unconfirmed_result=True):
            self.cli("recover", "--resume", success=False)
        journal.write_bytes(raw)
        self.apply("recover", "--rollback")
        self.assertEqual(self.inventory, before)
        self.assertIn("present", self.cli("setup_status", "--json"))

    def test_REQ_02_check_class_at_source_even_for_unselected_neighbour(self):
        self.module()
        neighbour = self.module("other", **{"class": "C"})
        self.assert_rejected("different classes")
        # A neighbour awaiting a license decision must not be installed or scanned.
        self.module("other", license={"status": "unclear"})
        (neighbour / "payload").symlink_to(self.profile)
        self.cli("install", "--source", self.extra, "--module", "demo")

    def test_REQ_02_private_names_and_tests_are_not_payload(self):
        module = self.module()
        for filename in ("credentials.toml", "service.env", ".credentials", "credentials.yml"):
            path = module / "en/skills/demo" / filename
            path.write_bytes(b"synthetic")
            with self.subTest(filename=filename):
                self.assert_rejected("private", preview=True)
            path.unlink()
        for directory in ("tests", "en/skills/demo/tests"):
            folder = module / directory
            folder.mkdir(parents=True)
            (folder / "test.py").write_text("raise SystemExit(4)")
        self.apply("install", "--source", self.extra, "--module", "demo")
        self.assertFalse(any("tests" in path.parts for path in (self.runtime / "modules/demo").rglob("*")))

    def test_REQ_02_commands_cannot_name_an_uninstalled_script(self):
        for kind in ("setup", "jobs", "mcp"):
            item = {"id": "test", "command": ["python3", "scripts/absent.py"]}
            if kind == "jobs":
                item.update(schedule="0 14 * * 5", client="codex")
            if kind == "mcp":
                item.update(provides=["tasks.read"])
            self.module(requires={"runtime": [{"name": "python3"}]}, **{kind: [item]})
            with self.subTest(kind=kind):
                self.assert_rejected("command path", preview=True)

    def test_REQ_02_setup_cannot_load_an_undeclared_extensionless_file_or_directory(self):
        for reference in ("initialize", "en/skills/demo"):
            with self.subTest(reference=reference):
                self.module(requires={"runtime": [{"name": "python3"}]},
                            setup=[{"id": "test", "command": ["python3", reference]}])
                self.assert_rejected("command path", preview=True)

    def test_REQ_05_setup_unchanged_arguments_and_installed_working_directory(self):
        folder = self.module(
            requires={"runtime": [{"name": "python3"}]}, tools=[{"id": "tools", "source": "scripts"}],
            setup=[{"id": "test", "command": ["python3", "scripts/initialize", "one value", "--test"]},
                   {"id": "flag", "command": ["python3", "-B", "scripts/initialize", "-m", "ok"]},
                   {"id": "inline", "command": ["python3", "-c", "assert __import__('sys').flags.isolated"]}])
        (folder / "scripts").mkdir()
        (folder / "scripts/initialize").write_text(
            "from pathlib import Path\nimport sys\n"
            "assert Path.cwd() == Path.home() / 'runtime/modules/demo'\n"
            "assert Path(__file__) == Path.cwd() / 'scripts/initialize'\n"
            "assert sys.flags.isolated and sys.flags.dont_write_bytecode\n"
            "assert sys.argv in (['scripts/initialize', 'one value', '--test'], ['scripts/initialize', '-m', 'ok'])\n"
            "Path.home().joinpath('setup-ok').write_text('ok')\n")
        self.apply("install", "--source", self.extra, "--module", "demo")
        self.apply("activate", "--module", "demo", "--entry", "setup/test")
        self.assertEqual((self.home / "setup-ok").read_bytes(), b"ok")
        self.assertTrue(self.inventory["activation"]["demo"]["setup"]["test"])
        self.apply("activate", "--module", "demo", "--entry", "setup/flag")
        self.assertTrue(self.inventory["activation"]["demo"]["setup"]["flag"])
        self.apply("activate", "--module", "demo", "--entry", "setup/inline")
        self.assertTrue(self.inventory["activation"]["demo"]["setup"]["inline"])

    def test_REQ_02_generated_rule_limit_for_both_languages(self):
        for language in ("de", "en"):
            with self.subTest(language=language):
                snapshot = build_package.source_snapshot(language)
                path = Path(build_package.languages.get(language).core_path)
                original, identity = snapshot[path]
                snapshot[path] = original + b"x" * 12001, identity
                with self.assertRaisesRegex(build_package.BuildError, "12000"):
                    build_package.package_contents(snapshot, language)

    def test_REQ_03_refuse_aliases_before_client_generation(self):
        module = self.module(agents=[{"id": "example", "source": {"en": "en/agents/example.md"}}])
        path = module / "en/agents/example.md"
        path.parent.mkdir()
        path.write_text("---\nname: tagesstart\ndescription: Synthetic.\nmodel_class: synthetic\n---\nBody\n")
        self.assert_rejected("agent name")

    def test_REQ_02_core_is_independent_and_public_ids_are_reserved(self):
        core = build_package.source_snapshot("de").contracts["kern"]
        dependent = {**core, "requires": {"modules": [{"id": "other", "min": "1.0.0"}]}}
        with self.subTest(core=True), self.assertRaisesRegex(module_contract.ContractError, "independent"):
            module_contract.validate(dependent, "kern")
        for category in ("B", "C"):
            folder = self.module("aios-coding", **{"class": category})
            with self.subTest(category=category), self.assertRaisesRegex(module_contract.ContractError, "class A"):
                module_contract.validate(json.loads((folder / "modul.json").read_bytes()), "aios-coding")
