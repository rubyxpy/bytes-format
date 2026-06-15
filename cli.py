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
    bytes_val = int(bytes_val)
    
    if unit:
        unit = unit.upper()
        units = {
            'B': 1,
            'KB': 1024, 'K': 1024,
            'MB': 1024**2, 'M': 1024**2,
            'GB': 1024**3, 'G': 1024**3,
            'TB': 1024**4, 'T': 1024**4,
        }
        if unit in units:
            divisor = units[unit]
            result = bytes_val / divisor
            unit_label = unit if unit in ['B', 'KB', 'MB', 'GB', 'TB'] else unit + 'B'
            return f"{result:.{decimal}f} {unit_label}"
    
    # Auto-select best unit
    units_list = [('TB', 1024**4), ('GB', 1024**3), ('MB', 1024**2), ('KB', 1024), ('B', 1)]
    
    for unit_name, divisor in units_list:
        if bytes_val >= divisor:
            result = bytes_val / divisor
            return f"{result:.{decimal}f} {unit_name}"
    
    return f"{bytes_val} B"


def main() -> int:
    """Main CLI entry point."""
    parser = argparse.ArgumentParser(
        description='Format and convert byte values with units'
    )
    parser.add_argument(
        'value',
        help='Byte value to format (e.g., 1024, 1.5KB, 2GB)'
    )
    parser.add_argument(
        '-u', '--unit',
        help='Output unit (B, KB, MB, GB, TB)',
        default=None
    )
    parser.add_argument(
        '-d', '--decimal',
        type=int,
        default=2,
        help='Number of decimal places (default: 2)'
    )
    
    args = parser.parse_args()
    
    try:
        bytes_val = parse_bytes(args.value)
        formatted = format_bytes(bytes_val, args.unit, args.decimal)
        print(formatted)
        return 0
    except ValueError as e:
        print(f"Error: {e}", file=sys.stderr)
        return 1


if __name__ == '__main__':
    sys.exit(main())
