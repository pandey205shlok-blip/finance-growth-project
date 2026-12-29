import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent
SCRIPTS = [
    "01_clean.py",
    "02_summary.py",
    "03_figures.py",
    "04_regressions.py",
    "05_format_tables.py",
]

for script in SCRIPTS:
    print("Running", script)
    subprocess.run(
        [sys.executable, str(ROOT / "code" / script)],
        check=True,
        cwd=ROOT,
    )

print("Done. Tables are in output/tables and figures in output/figures.")
