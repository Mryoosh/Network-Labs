"""Discover responsive IPv4 hosts in a network using ping."""

from ipaddress import ip_network
import platform
import subprocess
import sys


def is_up(address: str) -> bool:
    count_flag = "-n" if platform.system().lower() == "windows" else "-c"
    result = subprocess.run(["ping", count_flag, "1", address], capture_output=True, text=True)
    return result.returncode == 0


def main() -> None:
    if len(sys.argv) != 2:
        raise SystemExit("Usage: python network_discovery.py NETWORK/CIDR")

    for host in ip_network(sys.argv[1], strict=False).hosts():
        status = "UP" if is_up(str(host)) else "DOWN"
        print(f"{host}: {status}")


if __name__ == "__main__":
    main()
