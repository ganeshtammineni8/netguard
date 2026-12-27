"""Save the config of every device in the inventory."""
from pathlib import Path

import yaml

from netguard.collect import collect_all

COMMAND = "cat /tmp/running.cfg"

devices = yaml.safe_load(Path("inventory.yaml").read_text())
results, failed = collect_all(devices, COMMAND)

Path("backups").mkdir(exist_ok=True)
for name, config in results.items():
    Path(f"backups/{name}.cfg").write_text(config + "\n")
    print(f"SAVED   {name}")
for name, reason in failed.items():
    print(f"FAILED  {name}: {reason}")
