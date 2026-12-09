"""Apply a command list to Cisco IOS devices with per-device error handling."""

from getpass import getpass
from pathlib import Path
import sys

from netmiko import ConnectHandler
from netmiko.exceptions import NetmikoAuthenticationException, NetmikoTimeoutException
from paramiko.ssh_exception import SSHException


def read_lines(path: str) -> list[str]:
    return [line.strip() for line in Path(path).read_text().splitlines() if line.strip()]


def main() -> None:
    if len(sys.argv) != 3:
        raise SystemExit("Usage: python netmiko_error_management.py devices.txt commands.txt")

    username = input("SSH username: ")
    password = getpass("SSH password: ")
    devices, commands = read_lines(sys.argv[1]), read_lines(sys.argv[2])

    for host in devices:
        device = {"device_type": "cisco_ios", "host": host, "username": username, "password": password}
        try:
            with ConnectHandler(**device) as connection:
                print(f"{host}: connected")
                print(connection.send_config_set(commands))
        except NetmikoAuthenticationException:
            print(f"{host}: authentication failed")
        except NetmikoTimeoutException:
            print(f"{host}: connection timed out")
        except SSHException as error:
            print(f"{host}: SSH error: {error}")
        except Exception as error:
            print(f"{host}: unexpected error: {error}")


if __name__ == "__main__":
    main()
