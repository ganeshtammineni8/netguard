"""Log in to devices and fetch text from them."""
import os
from concurrent.futures import ThreadPoolExecutor

from netmiko import ConnectHandler, NetmikoAuthenticationException, NetmikoTimeoutException


def run_command(device, command):
    """Log in, run one command and return what the device prints."""
    connection = ConnectHandler(password=os.environ["NET_PASSWORD"], **device)
    output = connection.send_command(command)
    connection.disconnect()
    return output.strip()


def collect_all(devices, command):
    """Run a command on many devices at once. One bad device does not stop the rest."""
    results = {}
    failed = {}
    with ThreadPoolExecutor(max_workers=10) as pool:
        jobs = {}
        for name, device in devices.items():
            jobs[name] = pool.submit(run_command, device, command)
        for name, job in jobs.items():
            try:
                results[name] = job.result()
            except NetmikoTimeoutException:
                failed[name] = "no answer"
            except NetmikoAuthenticationException:
                failed[name] = "wrong login"
    return results, failed
