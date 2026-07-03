#!/usr/bin/env python3
"""Simple unit converter CLI — MVP for cursor-github-mvp homework."""

from __future__ import annotations

import argparse
import sys

from validators import validate_celsius, validate_km

KM_TO_MI = 0.621371
C_TO_F_OFFSET = 32
C_TO_F_RATIO = 9 / 5
VERSION = "0.2.0"


def km_to_miles(km: float) -> float:
    return km * KM_TO_MI


def celsius_to_fahrenheit(celsius: float) -> float:
    return celsius * C_TO_F_RATIO + C_TO_F_OFFSET


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        description="Convert kilometers to miles or Celsius to Fahrenheit.",
    )
    parser.add_argument(
        "--version",
        action="version",
        version=f"%(prog)s {VERSION}",
    )
    subparsers = parser.add_subparsers(dest="command", required=True)

    km_parser = subparsers.add_parser("km", help="Convert kilometers to miles")
    km_parser.add_argument("value", type=float, help="Distance in kilometers")

    c_parser = subparsers.add_parser("c", help="Convert Celsius to Fahrenheit")
    c_parser.add_argument("value", type=float, help="Temperature in Celsius")

    return parser


def main(argv: list[str] | None = None) -> int:
    parser = build_parser()
    args = parser.parse_args(argv)

    try:
        if args.command == "km":
            value = validate_km(args.value)
            result = km_to_miles(value)
            print(f"{value} km = {result:.2f} mi")
        elif args.command == "c":
            value = validate_celsius(args.value)
            result = celsius_to_fahrenheit(value)
            print(f"{value} °C = {result:.2f} °F")
        else:
            parser.print_help()
            return 1
    except ValueError as error:
        print(f"Error: {error}", file=sys.stderr)
        return 1

    return 0


if __name__ == "__main__":
    sys.exit(main())
