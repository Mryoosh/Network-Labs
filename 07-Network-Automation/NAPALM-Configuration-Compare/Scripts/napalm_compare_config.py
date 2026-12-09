"""Safely compare and optionally commit a Cisco IOS candidate configuration."""

from getpass import getpass
from pathlib import Path
import sys

from napalm import get_network_driver


def main() -> None:
    if len(sys.argv) != 3:
        raise SystemExit("Usage: python napalm_compare_config.py DEVICE_IP candidate.cfg")

    host, candidate = sys.argv[1], Path(sys.argv[2])
    if not candidate.is_file():
        raise SystemExit(f"Candidate configuration not found: {candidate}")

    driver = get_network_driver("ios")
    device = driver(host, input("Username: "), getpass("Password: "))
    device.open()
    try:
        device.load_merge_candidate(filename=str(candidate))
        diff = device.compare_config()
        if not diff:
            print("No changes required.")
            device.discard_config()
            return

        print("Proposed changes:\n" + diff)
        if input("Commit these changes? [y/N]: ").lower() == "y":
            device.commit_config()
            print("Configuration committed.")
        else:
            device.discard_config()
            print("Candidate configuration discarded.")
    finally:
        device.close()


if __name__ == "__main__":
    main()
