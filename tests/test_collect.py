from netmiko import NetmikoTimeoutException

from netguard import collect


def fake_run_command(device, command):
    """Pretend to log in. The device called 'bad' never answers."""
    if device["host"] == "bad":
        raise NetmikoTimeoutException("no answer")
    return "hostname sw-test"


class FakeConnection:
    """Pretend to be a device that sends an empty line first."""

    def send_command(self, command):
        return "\nhostname sw-test\n"

    def disconnect(self):
        pass


def test_one_bad_device_does_not_stop_the_rest(monkeypatch):
    monkeypatch.setattr(collect, "run_command", fake_run_command)
    devices = {"sw-01": {"host": "bad"}, "sw-02": {"host": "good"}}
    results, failed = collect.collect_all(devices, "show run")
    assert results == {"sw-02": "hostname sw-test"}
    assert failed == {"sw-01": "no answer"}


def test_empty_lines_are_removed(monkeypatch):
    monkeypatch.setenv("NET_PASSWORD", "test")
    monkeypatch.setattr(collect, "ConnectHandler", lambda **device: FakeConnection())
    assert collect.run_command({"host": "good"}, "show run") == "hostname sw-test"
