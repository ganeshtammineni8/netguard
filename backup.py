"""Save the config of every device in the inventory."""
from pathlib import Path

import yaml

from netguard.collect import collect_all

# Each device type has its own command for showing the config.
COMMANDS = {
    "nokia_srl": "info flat",
    "linux": "cat /tmp/running.cfg",
}

devices = yaml.safe_load(Path("inventory.yaml").read_text())
results = {}
failed = {}

for device_type, command in COMMANDS.items():
    group = {}
    for name, device in devices.items():
        if device["device_type"] == device_type:
            group[name] = device
    done, bad = collect_all(group, command)
    results.update(done)
    failed.update(bad)

Path("backups").mkdir(exist_ok=True)
for name, config in results.items():
    Path(f"backups/{name}.cfg").write_text(config + "\n")
    print(f"SAVED   {name}")
for name, reason in failed.items():
    print(f"FAILED  {name}: {reason}")
    old = Path(f"backups/{name}.cfg")
    if old.exists():
        old.rename(f"backups/{name}.old")
