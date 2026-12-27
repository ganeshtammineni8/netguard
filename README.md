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
    python3 guard.py approved backups

## Example output

    MISSING  dead-switch: no backup found
    DRIFT    practice-01
         -  transport input ssh
         +  transport input telnet ssh
    OK       practice-02

The exit code is 1 when something needs attention and 0 when everything matches.

## Tests

    python3 -m pytest -q

The tests use fake devices, so no real device is needed.

## Status

This is lab work. So far it has been tested against a Linux SSH container that serves a
sample Cisco config. Next: virtual network devices from more than one vendor.
