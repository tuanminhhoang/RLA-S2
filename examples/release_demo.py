"""Small standalone CLI for demonstrating conventional commits and releases."""

import argparse
import json


def main():
    parser = argparse.ArgumentParser(description="Print a sample MediRun status.")
    parser.add_argument("--service", default="MediRun", help="Name shown in the sample")
    output = parser.add_mutually_exclusive_group()
    output.add_argument("--json", dest="text", action="store_false", help="Print JSON (default)")
    output.add_argument("--text", action="store_true", help="Use the legacy text output")
    parser.set_defaults(text=False)
    args = parser.parse_args()
    status = {"service": " ".join(args.service.split()) or "MediRun", "status": "demo"}
    if args.text:
        print(f"{status['service']}: {status['status']}")
    else:
        print(json.dumps(status))


if __name__ == "__main__":
    main()
