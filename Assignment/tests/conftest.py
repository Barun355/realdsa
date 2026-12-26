import sys
from pathlib import Path

ASSIGNMENT_DIR = Path(__file__).resolve().parents[1]
REPO_DIR = ASSIGNMENT_DIR.parent
SOLUTIONS_DIR = ASSIGNMENT_DIR / "solutions"

sys.path.insert(0, str(SOLUTIONS_DIR))
