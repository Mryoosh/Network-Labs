"""Validate that a Cisco IOS device advertises a default route."""

from getpass import getpass
import sys

import paramiko


def main() -> None:
    if len(sys.argv) != 2:
        raise SystemExit("Usage: python validate_default_route.py DEVICE_IP")

    client = paramiko.SSHClient()
    client.load_system_host_keys()
    client.set_missing_host_key_policy(paramiko.AutoAddPolicy())
    client.connect(sys.argv[1], username=input("SSH username: "), password=getpass("SSH password: "), look_for_keys=False)
    try:
        _, stdout, _ = client.exec_command("show ip route")
        routes = stdout.read().decode()
        if "0.0.0.0/0" in routes or "Gateway of last resort" in routes:
            print("Default route found.")
        else:
            print("Default route not found.")
    finally:
        client.close()


if __name__ == "__main__":
    main()
