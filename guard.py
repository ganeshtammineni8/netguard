"""Compare every current config with its approved version."""
from pathlib import Path

from netguard.drift import find_drift

for path in sorted(Path("samples/approved").glob("*.cfg")):
    approved = path.read_text()
    current = (Path("samples/current") / path.name).read_text()
    changes = find_drift(approved, current)
    if changes:
        print(f"DRIFT  {path.stem}")
        for change in changes:
            print("    ", change)
    else:
        print(f"OK     {path.stem}")
