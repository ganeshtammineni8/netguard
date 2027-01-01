# netguard

Backs up device configs over SSH and reports any change that was not approved (drift).

## What it does

- reads the devices from `inventory.yaml`
- logs in to many devices at the same time with Netmiko
- saves each config, and reports any device that does not answer
- compares each config with its approved version, line by line

## Install

    python3 -m venv .venv
    source .venv/bin/activate
    pip install -r requirements.txt

## Run

The password is read from the environment, never from the code:

    export NET_PASSWORD=your-lab-password
    python3 backup.py

Approve the configs once, then check for changes at any time:

    mkdir -p approved && cp backups/*.cfg approved/
    python3 backup.py
    python3 guard.py approved backups

## Example output

One interface description was changed by hand on a Nokia SR Linux switch:

    SAVED   srl1
    FAILED  dead-switch: no answer
    DRIFT    srl1
         + set / interface ethernet-1/1 description "secret change"

If a device cannot be reached, its old backup is set aside and the check reports
`MISSING`, so an old config is never mistaken for the current one.

The exit code is 1 when something needs attention and 0 when everything matches.

## Tests

    python3 -m pytest -q

The tests use fake devices, so no real device is needed.

## Status

This is lab work. It has been tested against a Nokia SR Linux switch in containerlab and a
Linux SSH container that serves a sample Cisco config.
