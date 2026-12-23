"""Command line: ``python -m social_robotics DEMO --realm REALM``."""

import argparse
import os

from .demos import DEMOS
from .robot import run_demo


def main():
    parser = argparse.ArgumentParser(
        prog="python -m social_robotics",
        description="Run an interactive demo on the robot.",
        epilog="demos:\n"
        + "\n".join(f"  {name:<16}{demo.__doc__}" for name, demo in DEMOS.items()),
        formatter_class=argparse.RawDescriptionHelpFormatter,
    )
    parser.add_argument("demo", choices=DEMOS, metavar="DEMO")
    parser.add_argument(
        "--realm",
        default=os.environ.get("ROBOT_REALM"),
        help="the robot's session realm, like rie.0123abcd (default: $ROBOT_REALM)",
    )
    args = parser.parse_args()
    if not args.realm:
        parser.error("pass --realm or set the ROBOT_REALM environment variable")
    run_demo(DEMOS[args.demo], args.realm)


if __name__ == "__main__":
    main()
