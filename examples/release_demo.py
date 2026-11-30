"""Small standalone CLI for demonstrating conventional commits and releases."""

import argparse
import json


def main():
    parser = argparse.ArgumentParser(description="Print a sample MediRun status.")
    parser.add_argument("--service", default="MediRun", help="Name shown in the sample")
    parser.add_argument("--json", action="store_true", help="Print JSON instead of text")
    args = parser.parse_args()
    status = {"service": " ".join(args.service.split()) or "MediRun", "status": "demo"}
    if args.json:
        print(json.dumps(status))
    else:
        print(f"{status['service']}: {status['status']}")


if __name__ == "__main__":
    main()
