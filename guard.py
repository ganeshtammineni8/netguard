"""Compare every current config with its approved version.

Usage: python3 guard.py approved backups
"""
import sys
from pathlib import Path

from netguard.drift import find_drift

approved_folder = Path(sys.argv[1])
current_folder = Path(sys.argv[2])
problems = 0

for path in sorted(approved_folder.glob("*.cfg")):
    current_file = current_folder / path.name
    if not current_file.exists():
        print(f"MISSING  {path.stem}: no backup found")
        problems += 1
        continue
    changes = find_drift(path.read_text(), current_file.read_text())
    if changes:
        print(f"DRIFT    {path.stem}")
        for change in changes:
            print("    ", change)
        problems += 1
    else:
        print(f"OK       {path.stem}")

sys.exit(1 if problems else 0)
