"""Run installed, synthetic AIOS profiles with OS-isolated, loopback-only clients."""
import argparse
import json
from pathlib import Path
import shutil
import sys
import stat

sys.path.insert(0, str(Path(__file__).resolve().parent))
from client_fixture import ClientFixture

ROOT = Path(__file__).resolve().parents[3]
PYTHON = Path(sys.executable).resolve()
CODING = ROOT / "module/aios-coding"


def check(ok, label):
    if not ok:
        raise RuntimeError(label)


def local(fx, args, stdin=None):
    result = fx.local(args, input=stdin)
    check(result.returncode == 0, f"{Path(str(args[0])).name}: {result.stderr[-450:]}")
    return result.stdout.strip()


def copy_source(fx):
    sys.path.insert(0, str(ROOT / "scripts"))
    from package_rules import allowed_source

    def checked(directory, names):
        skip = []
        for name in names:
            if name in (".DS_Store", "__pycache__"):
                skip.append(name)
                continue
            path = Path(directory) / name
            info = path.lstat()
            folder = stat.S_ISDIR(info.st_mode)
            check(folder or (stat.S_ISREG(info.st_mode) and info.st_nlink == 1), "Unexpected source link")
            relative = path.relative_to(ROOT)
            core = relative.parts[:2] == ("module", "kern") and len(relative.parts) > 2
            label = relative.relative_to("module/kern") if core else relative
            check(allowed_source(str(label), directory=folder, core=core), "Unexpected private source")
        return skip

    source = fx.root / "source"
    source.mkdir()
    checked(ROOT, ["scripts", "module", "install.sh"])
    for name in ("scripts", "module"):
        shutil.copytree(ROOT / name, source / name, ignore=checked)
    shutil.copyfile(ROOT / "install.sh", source / "install.sh")
    return source


def install(fx, language):
    source = copy_source(fx)
    config = fx.home / "profile" / ("paths.json" if language == "en" else "pfade.json")
    config.parent.mkdir()
    data = {"schema_version": 1, "confirmed": True, "language": language,
            "clients": ["codex", "claude-code"],
            "paths": {"source": str(source), "profile": "~/profile", "runtime": "~/runtime",
                      "output": "~/output", "coding_roots": ["~/projects"], "customer_roots": []}}
    config.write_text(json.dumps(data))
    args = [PYTHON, "-BS", source / "scripts/install.py", "--config", config, "--home", fx.home,
            "--module", "aios-coding", "--apply"]
    local(fx, args, "yes\n")
    return config


def recreate(fx, language):
    builder = fx.home / "runtime/modules/kern/tools/skill_builder.py"
    source = fx.home / "runtime/modules/aios-coding" / language
    agent = "agenten" if language == "de" else "agents"
    for kind, path in (("agent", source / agent / "reviewer.md"), ("skill", source / "skills/bug-scan/SKILL.md")):
        text = path.read_text()
        header, body = text.split("\n---\n", 1)
        fields = dict(line.split(": ", 1) for line in header.splitlines()[1:])
        out = fx.local([PYTHON, "-IBS", builder, kind, fields["name"],
                        json.loads(fields["description"])], input=body)
        check(out.returncode == 0 and out.stdout == text, "Builder mismatch: " + kind)


def probe(fx, client, language):
    de = language == "de"
    invoke = "/" if client == "claude" else "$"
    prefix = f"{client} {language}"
    explicit = "Starte ausschließlich nach ausdrücklichem Aufruf." if de else "Start only on explicit invocation."
    normal = fx.run(client, "HTML example", [], expected_skill_text=explicit)
    check(normal.exit_code == 0 and normal.requests and not normal.skill_loaded, "Implicit start: " + prefix)
    for name, marker in (("fde", explicit),
                         ("bug-scan", "Fehler in Zustandsübergängen suchen" if de else "Find broken state transitions"),
                         ("precommit-review", "Bei einem Auftrag aus AIOS Coding" if de else "For an AIOS Coding assignment")):
        result = fx.run(client, invoke + name + " example", [], expected_skill_text=marker)
        check(result.exit_code == 0 and result.skill_loaded, f"{prefix} did not load {name}")
        print(prefix, "loaded", name, flush=True)
    instruction = "Arbeite unabhängig und ausschließlich lesend." if de else "Work independently and read only."
    for model, effort in (("aios-local-test", "high"), ("aios-local-second", "medium")):
        result = fx.run(client, "Synthetic review", [{"kind": "reviewer"}], model=model, effort=effort,
                        expected_reviewer_text=instruction)
        check(result.exit_code == 0 and result.reviewer_loaded and result.reviewer_text_loaded and result.ids_distinct,
              f"{prefix} reader={result.reviewer_loaded}, text={result.reviewer_text_loaded}, "
              f"contexts={result.ids_distinct}, exit={result.exit_code}")
        check(len(result.models) >= 2 and set(result.models) == {model}, "Model mismatch: " + prefix)
        if client == "codex":
            check(set(result.efforts) == {effort}, "Effort mismatch: " + prefix)
        print(prefix, "reviewer with separate context, inherited", model,
              effort if client == "codex" else "", flush=True)


def fixture():
    return ClientFixture(claude_cli=Path(shutil.which("claude")), codex_cli=Path(shutil.which("codex")))


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--client", choices=("codex", "claude"))
    parser.add_argument("--language", choices=("de", "en"))
    args = parser.parse_args()
    for lang in ([args.language] if args.language else ("de", "en")):
        for target in ([args.client] if args.client else ("codex", "claude")):
            # Some --version entry points leave executable links in CODEX_HOME.
            # Do not reuse this profile or relax the fixture's link policy.
            with fixture() as version:
                binary = version.claude_cli if target == "claude" else version.codex_cli
                print(target, local(version, [binary, "--version"]), flush=True)
            with fixture() as profile:
                install(profile, lang)
                recreate(profile, lang)
                probe(profile, target, lang)
