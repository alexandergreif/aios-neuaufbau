"""Skill metadata is inspected in the source checkout. Both clients get the original bytes."""

from pathlib import Path
import re
import sys
import unittest

from test_module_lifecycle import ModuleCase, PACKAGE, snapshot

sys.path.insert(0, str(PACKAGE / "scripts"))
import client_mapping
import check_skill_loader
from module_contract import ContractError
import module_layout
import skill_frontmatter


def skill(fields, body="Read agents/openai.yaml for invocation policy.\n"):
    return f"---\n{fields}\n---\n{body}".encode()


def inspect(raw, *, policy=None, document=None, category="B", warnings=None):
    contract = {"id": "sample", "class": category,
                "skills": [{"id": "demo", "source": {"de": "de/skills/demo"}}]}
    files = {"de/skills/demo/SKILL.md": (raw, None)}
    if policy is not None:
        document = f"policy:\n  allow_implicit_invocation: {policy}\n"
    if document is not None:
        files["de/skills/demo/agents/openai.yaml"] = (document.encode(), None)
    return module_layout.inspect_skills(contract, files, "de", [] if warnings is None else warnings)


class SkillFrontmatter(unittest.TestCase):
    def test_REQ_02_policy_checks_the_declared_boolean_only(self):
        manual = skill("name: demo\ndescription: Check.\ndisable-model-invocation: true")
        for document in (
                "other:\n  allow_implicit_invocation: false\n",
                "notes: |\n  allow_implicit_invocation: false\n",
                "policy:\n  nested:\n    allow_implicit_invocation: false\n",
                "policy:\n  - allow_implicit_invocation: false\n",
                "policy:\n  allow_implicit_invocation: 'false'\n",
                "policy:\n  allow_implicit_invocation: |-\n    false\n",
                "policy: {allow_implicit_invocation:false}\n",
                "policy:\n  allow_implicit_invocation: false\n  allow_implicit_invocation: 'true'\n",
                "policy:\n  allow_implicit_invocation: false\npolicy:\n  note: ignored\n",
                "policy:\n  allow_implicit_invocation: false\n---\nother: text\n",
                "policy:\n  allow_implicit_invocation: false\n  <<: *alias\n"):
            with self.subTest(document=document), self.assertRaises(ContractError):
                inspect(manual, document=document)

    def test_REQ_02_policy_accepts_correct_field_with_other_metadata(self):
        manual = skill("name: demo\ndescription: >-\n  Check.\ndisable-model-invocation: true")
        for document in (
                "policy:\n  allow_implicit_invocation: false # manual\n",
                "policy: {allow_implicit_invocation: false}\n",
                'policy: {"allow_implicit_invocation":false}\n',
                "---\r\ninterface:\r\n  display_name: Demo\r\npolicy:\r\n  allow_implicit_invocation: false\r\n",
                "notes: |\n  allow_implicit_invocation: true\npolicy:\n  allow_implicit_invocation: false\n",
                "other:\n  allow_implicit_invocation: true\npolicy:\n  allow_implicit_invocation: false\n"):
            with self.subTest(document=document):
                self.assertEqual(inspect(manual, document=document), (6, {"demo": False}))
        self.assertEqual(inspect(skill("name: demo\ndescription: Text"), policy="true")[1], {"demo": True})

    def test_REQ_02_policy_switch_is_not_a_quoted_or_literal_string(self):
        for value in ("'true'", '"false"', "|-\n  true", ">-\n  false"):
            with self.subTest(value=value), self.assertRaises(ContractError):
                inspect(skill(f"name: demo\ndescription: Example\ndisable-model-invocation: {value}"),
                        policy="false" if "true" in value else "true")

    def test_REQ_02_literal_folded_and_wrapped_descriptions(self):
        examples = [
            ("|\n  First line\n  Second line", "First line\nSecond line\n"),
            ("|-\n  Use: A # B\n  ---\n  More", "Use: A # B\n---\nMore"),
            (">- # summary\n  One\n  two\n\n  three", "One two\nthree"),
            (">2-\n  A\n    B\n  C", "A\n  B\nC"),
            ("|+\n  A\n\n", "A\n\n\n"),
            ("A long example\n  with another line", "A long example with another line"),
            ("'A # and ''two'' words' # notes", "A # and 'two' words"),
            ('"Two: # examples" # notes', "Two: # examples"),
        ]
        for value, expected in examples:
            with self.subTest(value=value):
                raw = skill(f"name: demo\ndescription: {value}")
                self.assertEqual(inspect(raw), (len(expected), {"demo": True}))

    def test_REQ_02_nested_fields_cannot_change_invocation_or_description(self):
        raw = skill("""# Optional metadata
metadata:
  name: other
  description: |
    Different content.
  disable-model-invocation: true
  tags: [one, 'two, three']
  authors:
    - name: Example
      roles:
        - reviewer
        - editor
    - name: 'A: B'
      roles: [reader]
name: demo
description: Real
allowed-tools:
  - Read
  - "Bash(git status:*)"
extra: {nested: [a, b], "flag": true}""")
        for category in ("A", "B", "C"):
            with self.subTest(category=category):
                self.assertEqual(inspect(raw, category=category), (4, {"demo": True}))

    def test_REQ_02_invocation_is_checked_after_nested_metadata(self):
        raw = skill("name: demo\nmetadata:\n  disable-model-invocation: false\n"
                    "disable-model-invocation: true # manual\ndescription: >-\n  Example")
        self.assertEqual(inspect(raw, policy="false"), (7, {"demo": False}))
        for policy in (None, "true"):
            with self.subTest(policy=policy), self.assertRaisesRegex(ContractError, "invocation"):
                inspect(raw, policy=policy)

    def test_REQ_02_count_complete_block_for_each_class(self):
        text = "x" * 150 + "\n  " + "y" * 149
        raw = skill(f"name: demo\ndescription: |\n  {text}")
        with self.assertRaisesRegex(ContractError, r"300 characters \(301\)"):
            inspect(raw, category="A")
        for category in ("B", "C"):
            warnings = []
            self.assertEqual(inspect(raw, category=category, warnings=warnings)[0], 301)
            self.assertEqual(warnings, ["sample: de/skills/demo description exceeds 300 characters (301)"])
        self.assertEqual(inspect(raw.replace(b"|\n", b"|-\n"), category="A")[0], 300)

    def test_REQ_02_reject_missing_duplicate_or_structured_control_fields(self):
        bad = [
            "metadata:\n  name: demo\ndescription: Text",
            "name: demo\nmetadata:\n  description: Text",
            "name: demo\ndescription: # empty",
            "name: demo\ndescription: |\n  ",
            "name: demo\ndescription: [one, two]",
            "name: demo\ndescription:\n  key: value",
            "name: demo\ndescription: {inner: value}",
            "name: demo\ndescription: Text\ndescription: More",
            "name: demo\ndescription: Text\nname: demo",
            "name: demo\ndescription: Text\ndisable-model-invocation:\n  - true",
            "name: demo\ndescription: Text\ndisable-model-invocation: false\ndisable-model-invocation: false",
            "name: demo\ndescription: Text\nmetadata:\n  name: x\n  name: y",
            "name: demo\ndescription: Text\nmetadata: {x: 1, x: 2}",
            "name: demo\ndescription: Text\nmetadata:\n  item: x\n bad: y",
            "name: demo\ndescription: Text\nmetadata:\n\titem: x",
            "name: demo\ndescription: Text\nmetadata: [x, y",
            "name: demo\ndescription: Text\nmetadata: !!python/object:test",
            "name: demo\ndescription: &reused Text\nmetadata: *reused",
            "name: demo\ndescription: Text\nmetadata: " + "[" * 1000 + "a" + "]" * 1000,
        ]
        for value in bad:
            with self.subTest(value=value[:70]), self.assertRaises(ContractError):
                inspect(skill(value))

    def test_REQ_03_structured_skills_do_not_relax_agent_fields(self):
        agent = skill("name: demo\ndescription: >-\n  Agent example\nmodel_class: synthetic")
        with self.assertRaises(ContractError):
            client_mapping.frontmatter(agent)

    def test_REQ_02_parsed_text_and_body_boundaries(self):
        examples = [
            ("|-\n  Text: # also text\n  ---\n    details", "Text: # also text\n---\n  details"),
            (">+\n  A\n  B\n\n  C\n", "A B\nC\n\n"),
            ("|-2\n    First line\n  Second", "  First line\nSecond"),
            ("\n  Text on the\n  following lines", "Text on the following lines"),
            ('"Double quoted\n  continuation"', "Double quoted continuation"),
            ("'Single quoted\n  continuation'", "Single quoted continuation"),
            ("'It''s a # symbol' # ignored", "It's a # symbol"),
            ("Value with https://example.invalid/#part # ignore", "Value with https://example.invalid/#part"),
        ]
        for value, expected in examples:
            with self.subTest(value=value):
                raw = skill(f"name: demo\ndescription: {value}\nmetadata:\n  category: test", "Body\n---\n")
                fields, body = skill_frontmatter.parse(raw.replace(b"\n", b"\r\n"))
                self.assertEqual(fields, {"name": "demo", "description": expected, "metadata": {"category": "test"}})
                self.assertEqual(body, "Body\r\n---\r\n")

    def test_REQ_02_compact_and_indented_collections(self):
        raw = skill("""name: demo
metadata:
  tags: [
    one,
    'two, three'
  ]
  contact:
    - name: Example
      roles: [reader, reviewer]
  extra: {"key":"A # B", list: [{type: note}, {}]}
allowed-tools:
- Read
- Write
description: Plain text""")
        fields, _ = skill_frontmatter.parse(raw)
        self.assertEqual(fields["allowed-tools"], ["Read", "Write"])
        self.assertEqual(fields["metadata"], {
            "tags": ["one", "two, three"],
            "contact": [{"name": "Example", "roles": ["reader", "reviewer"]}],
            "extra": {"key": "A # B", "list": [{"type": "note"}, {}]},
        })

    def test_REQ_02_ambiguous_values_and_unsupported_syntax_stop(self):
        prefix = "name: demo\ndescription: "
        for value in ("null", "~", "[]", "''", '""', '"broken', "'broken", '"a"#b', '"a" text',
                      "|0\n  example", ">\n   line\n  wrong", "text # end\n  hidden", "text\n  name: nested",
                      "ok\n'name': demo", "ok\nmetadata: [a, , b]", "ok\nmetadata: {a: b, 'a': c}",
                      "ok\nmetadata:\n  <<: *source", "ok\nmetadata: &id\n  foo: bar",
                      "ok\nmetadata:\n" + "".join("  " * i + "key:\n" for i in range(1, 80)) + "  " * 80 + "x"):
            with self.subTest(value=value[:60]), self.assertRaises(ContractError):
                inspect(skill(prefix + value))
        for raw in (b"---\nname: demo\ndescription: \xff\n---\ntext", b"---\nname: demo\ndescription: ok\n",
                    skill("name: demo\ndescription: Example", "  \n")):
            with self.subTest(raw=raw), self.assertRaises(ContractError):
                inspect(raw)

    def test_REQ_03_loader_expectations_use_full_header_without_running_clients(self):
        sources = {Path("demo/SKILL.md"): skill("name: demo\ndescription: |-\n  A\n  ---\n  B", "Body\n---\nEnd"),
                   Path("demo/other.md"): b"ignored"}
        self.assertEqual(check_skill_loader.skill_expectations(sources),
                         ({"demo": "A\n---\nB"}, {"demo": "Body\n---\nEnd"}))

    def test_REQ_02_text_fields_require_text_not_implicit_boolean_or_number(self):
        for value in ("true", "False", "123", "-12.75", "1.5e+4"):
            with self.subTest(value=value):
                with self.assertRaises(ContractError):
                    inspect(skill("name: demo\ndescription: " + value))
                self.assertEqual(inspect(skill(f'name: demo\ndescription: "{value}"'))[0], len(value))

    def test_REQ_02_indented_comments_never_switch_fields(self):
        raw = skill("""name: "demo"
  # description: wrong
metadata:
  tags: [one,
    # two,
    three]
description: 'Read this'
  # disable-model-invocation: true""")
        self.assertEqual(inspect(raw), (9, {"demo": True}))
        self.assertEqual(skill_frontmatter.parse(raw)[0]["metadata"]["tags"], ["one", "three"])


class SkillInstallation(ModuleCase):
    def test_REQ_03_policy_wrong_path_blocks_install(self):
        folder = self.module() / "en/skills/demo"
        (folder / "SKILL.md").write_bytes(skill("name: demo\ndescription: Example\ndisable-model-invocation: true"))
        (folder / "agents").mkdir()
        (folder / "agents/openai.yaml").write_text("other:\n  allow_implicit_invocation: false\n")
        before = snapshot(self.home)
        error = self.apply("install", "--source", self.extra, "--module", "demo", success=False)
        self.assertIn("demo/en/skills/demo/agents/openai.yaml", error)
        self.assertEqual(snapshot(self.home), before)

    def test_REQ_03_policy_text_in_block_cannot_update_existing_module(self):
        folder = self.module() / "en/skills/demo"
        (folder / "SKILL.md").write_bytes(skill("name: demo\ndescription: Example\ndisable-model-invocation: true"))
        policy = folder / "agents/openai.yaml"
        policy.parent.mkdir()
        policy.write_text("policy:\n  allow_implicit_invocation: false\n")
        self.apply("install", "--source", self.extra, "--module", "demo")
        before = snapshot(self.home)
        policy.write_text("notes: |\n  allow_implicit_invocation: false\n")
        error = self.apply("update", success=False)
        self.assertIn("demo/en/skills/demo/agents/openai.yaml", error)
        self.assertEqual(snapshot(self.home), before)
        policy.write_text("policy:\n  allow_implicit_invocation: false # manual\n")
        self.apply("update")
        self.assertEqual((self.home / ".agents/skills/demo/agents/openai.yaml").read_bytes(), policy.read_bytes())

    def test_REQ_03_structured_skill_preview_install_update_and_remove(self):
        self.apply("install")
        core = snapshot(self.runtime / "modules/kern")
        path = self.module() / "en/skills/demo/SKILL.md"
        args = ("--source", self.extra, "--module", "demo")
        before = snapshot(self.home)
        sizes = r"(codex|claude-code): (\d+) description characters"
        base = dict(re.findall(sizes, self.cli("update")))
        self.assertEqual(set(base), {"codex", "claude-code"})
        first = skill("name: demo\ndescription: >-\n  One\n  two\nmetadata:\n  category: test\n"
                      "  tags:\n    - review\n    - checks", "\nBody\n---\nMore\n").replace(b"\n", b"\r\n")
        path.write_bytes(first)
        preview = self.cli("update", *args)
        self.assertEqual({key: str(int(n) + len("One two")) for key, n in base.items()},
                         dict(re.findall(sizes, preview)))
        self.assertEqual(snapshot(self.home), before)
        self.apply("update", *args)
        links = [self.home / client / "skills/demo" for client in (".claude", ".agents")]
        for link in links:
            self.assertEqual((link / "SKILL.md").read_bytes(), first)
        installed = snapshot(self.home)
        path.write_bytes(skill("name: demo\ndescription: |-\n  Text\nmetadata: {x: one, x: two}"))
        self.assertIn("duplicate", self.apply("update", success=False))
        self.assertEqual(snapshot(self.home), installed)
        second = skill("name: demo\nmetadata: {category: test}\ndescription: |\n  One\n  two")
        path.write_bytes(second)
        self.apply("update")
        for link in links:
            self.assertEqual((link / "SKILL.md").read_bytes(), second)
        self.assertIn("present", self.cli("setup_status", "--json"))
        self.apply("uninstall", "--module", "demo")
        self.assertTrue(all(not link.exists() and not link.is_symlink() for link in links))
        self.assertEqual(snapshot(self.runtime / "modules/kern"), core)

    def test_REQ_03_invalid_skill_cannot_change_test_profile(self):
        path = self.module(**{"class": "C"}) / "en/skills/demo/SKILL.md"
        before = snapshot(self.home)
        path.write_bytes(skill("name: demo\ndescription: [one, two]"))
        message = self.apply("install", "--source", self.extra, "--module", "demo", success=False)
        self.assertIn("demo/en/skills/demo/SKILL.md", message)
        self.assertEqual(snapshot(self.home), before)
