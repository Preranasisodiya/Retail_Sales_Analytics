"""Entrypoint for Retail Sales Analytics.

Run:
    python scripts/trigger.py --action all
    python scripts/trigger.py --action create_schema
    python scripts/trigger.py --action etl

"""

import argparse

# Import pipeline modules from the same package/folder
from create_schema import main as create_schema_main
from etl_load import main as etl_main


def run(action: str):
    """Run requested action(s)."""
    if action in ("create_schema", "all"):
        print("🔧 Creating schema...")
        create_schema_main()

    if action in ("etl", "all"):
        print("🚀 Running ETL...")
        etl_main()


def parse_args():
    parser = argparse.ArgumentParser(description="Retail Sales Analytics entrypoint CLI")
    parser.add_argument(
        "--action",
        choices=["create_schema", "etl", "all"],
        default="all",
        help="Action to run (default: all)",
    )
    return parser.parse_args()


if __name__ == "__main__":
    args = parse_args()
    run(args.action)

