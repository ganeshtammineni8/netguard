"""Compare an approved config with the current one."""
import difflib


def find_drift(approved, current):
    """Return the lines that were removed (-) or added (+)."""
    changes = []
    for line in difflib.ndiff(approved.splitlines(), current.splitlines()):
        if line.startswith("- ") or line.startswith("+ "):
            changes.append(line)
    return changes
