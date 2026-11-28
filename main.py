import argparse
from garden_planner.gui import launch_gui
from garden_planner.cli import run_cli

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Community Garden Planner")
    parser.add_argument("--cli", action="store_true", help="Launch the terminal menu instead of the desktop app")
    args = parser.parse_args()
    if args.cli: run_cli()
    else: launch_gui()
