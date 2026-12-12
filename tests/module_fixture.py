"""Small, valid bilingual source packages for tests that mutate their own checkout."""

import json
from pathlib import Path
import shutil

PACKAGE = Path(__file__).resolve().parents[1]


def fixture(root, names=("alpha",), references=False, template=False):
    base = root / "module/kern"
    if not (root / "scripts").exists():
        shutil.copytree(PACKAGE / "scripts", root / "scripts", ignore=shutil.ignore_patterns("__pycache__"))
    resources = [{"id": "capabilities", "source": "capabilities.json"}]
    config = {"schema": 1, "id": "kern", "class": "A", "version": "8.0.0-dev",
              "origin": {"type": "own"}, "license": {"status": "own"},
              "languages": ["de", "en"], "clients": ["codex", "claude-code"],
              "rules": {"de": "de/regeln/kern.md", "en": "en/rules/core.md"},
              "skills": [{"id": name, "source": {key: f"{key}/skills/{name}" for key in ("de", "en")}}
                         for name in names], "resources": resources}
    if references:
        resources.append({"id": "reference", "source": {"de": "de/referenzen", "en": "en/references"}})
    if template:
        resources.extend([{"id": "template", "source": {"de": "de/vorlagen", "en": "en/templates"}},
                          {"id": "config", "source": {"de": "de/konfiguration", "en": "en/configuration"}}])
    for key in ("de", "en"):
        for name in names:
            put(root, f"{key}/skills/{name}/SKILL.md", name.encode())
        put(root, config["rules"][key], b"# Kern\n" if key == "de" else b"# Core\n")
    if references:
        put(root, "en/references/storage.md", b"# Storage\n")
        put(root, "de/referenzen/ablage.md", b"# Ablage\n")
    if template:
        for path in ("de/vorlagen/profil.md", "en/templates/profile.md",
                     "de/konfiguration/.env.example", "en/configuration/.env.example"):
            put(root, path, b"# Template\n")
    (base / "modul.json").write_text(json.dumps(config))
    (base / "capabilities.json").write_text('["tasks.read"]')
    return root


def put(root, relative, data):
    path = root / "module/kern" / relative
    path.parent.mkdir(parents=True, exist_ok=True)
    if path.name == "SKILL.md":
        name = path.parent.name
        data = (f"---\nname: {name}\ndescription: Test {name}.\n---\nSee old.txt for the sample.\n".encode() + data)
    path.write_bytes(data)


def add_beta(root):
    path = root / "module/kern/modul.json"
    contract = json.loads(path.read_text())
    contract["skills"].append({"id": "beta", "source": {"de": "de/skills/beta", "en": "en/skills/beta"}})
    for code in ("de", "en"):
        put(root, f"{code}/skills/beta/SKILL.md", b"beta")
    path.write_text(json.dumps(contract))
