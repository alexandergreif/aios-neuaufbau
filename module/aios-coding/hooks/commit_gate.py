"""Check the staged state only. Never invoke the project's test suite."""
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
from client_hooks import run

if __name__ == "__main__":
    sys.exit(run("commit"))
