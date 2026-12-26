"""Log in to devices and fetch text from them."""
import os

from netmiko import ConnectHandler, NetmikoAuthenticationException, NetmikoTimeoutException


def run_command(device, command):
    """Log in, run one command and return what the device prints."""
    connection = ConnectHandler(password=os.environ["NET_PASSWORD"], **device)
    output = connection.send_command(command)
    connection.disconnect()
    return output


def collect_all(devices, command):
    """Run a command on every device. One bad device does not stop the rest."""
    results = {}
    failed = {}
    for name, device in devices.items():
        try:
            results[name] = run_command(device, command)
        except NetmikoTimeoutException:
            failed[name] = "no answer"
        except NetmikoAuthenticationException:
            failed[name] = "wrong login"
    return results, failed
