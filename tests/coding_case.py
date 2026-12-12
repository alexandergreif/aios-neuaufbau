"""Temporary projects. Never let the parent's repository or hooks leak into Git."""
import json
import os
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

MODULE = Path(__file__).resolve().parents[1] / "module/aios-coding"
SCRIPTS = MODULE / "scripts"
sys.path.insert(0, str(SCRIPTS))


class ProjectCase(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory(prefix="aios-coding-")
        self.addCleanup(temp.cleanup)
        self.root = Path(temp.name).resolve()
        self.project = self.root / "work tree"
        self.project.mkdir()
        self.env = dict(PATH=os.environ["PATH"], HOME=str(self.root), TMPDIR=str(self.root),
                        GIT_CONFIG_GLOBAL=os.devnull, GIT_CONFIG_NOSYSTEM="1",
                        GIT_AUTHOR_NAME="Fixture", GIT_COMMITTER_NAME="Fixture",
                        GIT_AUTHOR_EMAIL="fixture@example.invalid", GIT_COMMITTER_EMAIL="fixture@example.invalid",
                        GIT_TERMINAL_PROMPT="0", GIT_NO_LAZY_FETCH="1", PYTHONDONTWRITEBYTECODE="1")
        self.git("init", "-q")
        self.git("config", "core.filemode", "true")

    def git(self, *args):
        return subprocess.check_output(["git", "-c", "core.hooksPath=" + os.devnull, *args],
                                       cwd=self.project, env=self.env, text=True).strip()

    def commit(self, title="fixture"):
        self.git("add", "--", ".")
        self.git("commit", "-qm", title)
        return self.git("rev-parse", "HEAD")

    def write(self, name, data):
        file = self.project / name
        file.parent.mkdir(parents=True, exist_ok=True)
        file.write_bytes(data if isinstance(data, bytes) else data.encode())
        return file

    def read(self, name):
        return (self.project / name).read_text()

    def json(self, name):
        return json.loads(self.read(name))

    def run_cli(self, *args, ok=True, stdin="", script=SCRIPTS / "coding.py", cwd=None, env=None):
        result = subprocess.run([sys.executable, "-IBS", str(script), *args], input=stdin, text=True,
                                capture_output=True, cwd=cwd or self.project, env=env or self.env, timeout=60)
        message = result.stdout + result.stderr
        self.assertNotIn("Traceback", message)
        if ok is not None:
            self.assertEqual(result.returncode == 0, ok, f"{args}\n{message}")
        return message.strip()

    def setup_plan(self, status="in Arbeit", *, contract="nein", kind="Verhalten", req="REQ-01",
                   more="", wait="", commands=None):
        template = (MODULE / "de/vorlagen/coding.md").read_text()
        base = self.git("rev-parse", "--short", "HEAD") if self.git("rev-list", "--all", "--max-count=1") else "leer"
        suite, single = commands or ("python3 -m unittest discover -s tests",
                                      "python3 -m unittest discover -s tests -k {req_ident}")
        for key, value in (("Basis", base), ("Testbefehl", suite), ("Testbefehl je Kennung", single)):
            template = template.replace(key + ":\n", key + ": " + value + "\n")
        for marker, rows in (("Offene Entscheidungen", "| REQ-01 | Wert | liefert zwei |\n"),
                             ("Schritte", "| DEC-01 | Welche Form? |\n"),
                             ("Freigaben", f"| S1 | Wert | {req} | {kind} | {contract} | {wait} | {status} |\n" + more)):
            template = template.replace("\n\n### " + marker, "\n" + rows + "\n### " + marker)
        self.write(".aios/NOTIZEN.md", "# Notizen\n")
        self.write(".aios/PLAN.md", template)
        return template
