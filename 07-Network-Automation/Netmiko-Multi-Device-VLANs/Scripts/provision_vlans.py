"""Provision a VLAN range on every Cisco IOS host in a text inventory."""

from getpass import getpass
from pathlib import Path
import sys

from netmiko import ConnectHandler


def main() -> None:
    if len(sys.argv) != 4:
        raise SystemExit("Usage: python provision_vlans.py devices.txt START_VLAN END_VLAN")

    hosts = [line.strip() for line in Path(sys.argv[1]).read_text().splitlines() if line.strip()]
    start, end = int(sys.argv[2]), int(sys.argv[3])
    username, password = input("SSH username: "), getpass("SSH password: ")
    commands = [command for vlan in range(start, end + 1) for command in (f"vlan {vlan}", f"name Department_{vlan}")]

    for host in hosts:
        device = {"device_type": "cisco_ios", "host": host, "username": username, "password": password}
        with ConnectHandler(**device) as connection:
            print(f"{host}:\n{connection.send_config_set(commands)}")


if __name__ == "__main__":
    main()
