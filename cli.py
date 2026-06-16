#!/usr/bin/env python3
import argparse
import sys
import re
from typing import Optional, Union


def parse_bytes(value: str) -> int:
    """Parse a byte string with units into integer bytes."""
    value = value.strip().upper()
    match = re.match(r'^([0-9.]+)\s*([KMGT]?I?B?)$', value)
    
    if not match:
        try:
            return int(float(value))
        except ValueError:
            raise ValueError(f"Invalid byte format: {value}")
    
    number, unit = match.groups()
    number = float(number)
    
    units = {
        '': 1, 'B': 1,
        'K': 1024, 'KB': 1024, 'KIB': 1024,
        'M': 1024**2, 'MB': 1024**2, 'MIB': 1024**2,
        'G': 1024**3, 'GB': 1024**3, 'GIB': 1024**3,
        'T': 1024**4, 'TB': 1024**4, 'TIB': 1024**4,
    }
    
    multiplier = units.get(unit, 1)
    return int(number * multiplier)


def format_bytes(bytes_val: Union[int, str], unit: Optional[str] = None, decimal: int = 2) -> str:
    """Format bytes into human-readable string."""
    # Placeholder implementation; detailed logic is addressed in a separate PR.
    if isinstance(bytes_val, str):
        try:
            bytes_val = int(float(bytes_val))
        except ValueError:
            raise ValueError(f"Invalid bytes value: {bytes_val}")
    if unit:
        units = {
            'B': 1,
            'KB': 1024,
            'MB': 1024**2,
            'GB': 1024**3,
            'TB': 1024**4,
        }
        factor = units.get(unit.upper())
        if not factor:
            raise ValueError(f"Unsupported unit: {unit}")
        return f"{bytes_val / factor:.{decimal}f} {unit.upper()}"
    # Default automatic scaling
    thresholds = [
        (1024**4, 'TB'),
        (1024**3, 'GB'),
        (1024**2, 'MB'),
        (1024, 'KB'),
    ]
    for factor, suffix in thresholds:
        if bytes_val >= factor:
            return f"{bytes_val / factor:.{decimal}f} {suffix}"
    return f"{bytes_val} B"


def _cli_main() -> None:
    """Command‑line interface for parsing and formatting byte values.

    Usage examples:
        $ python cli.py "1.5 MB"
        1.5 MB
        $ python cli.py "1536" -u KB -d 1
        1.5 KB
    """
    parser = argparse.ArgumentParser(description="Parse and format byte values.")
    parser.add_argument(
        "value",
        help="Byte value with optional unit (e.g., '1.5 MB' or '1536').",
    )
    parser.add_argument(
        "-u",
        "--unit",
        choices=["B", "KB", "MB", "GB", "TB"],
        help="Target unit for formatting the output.",
    )
    parser.add_argument(
        "-d",
        "--decimal",
        type=int,
        default=2,
        help="Number of decimal places in formatted output (default: 2).",
    )
    args = parser.parse_args()

    # Parse the input into an integer byte count.
    try:
        bytes_val = parse_bytes(args.value)
    except ValueError as exc:
        parser.error(str(exc))

    # Format according to requested unit/decimal settings.
    try:
        output = format_bytes(
            bytes_val,
            unit=args.unit,
            decimal=args.decimal,
        )
    except ValueError as exc:
        parser.error(str(exc))

    print(output)


if __name__ == "__main__":
    _cli_main()
