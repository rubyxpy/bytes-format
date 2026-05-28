#!/usr/bin/env python3
import argparse
import sys
import re


def parse_bytes(value):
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


def format_bytes(bytes_val, unit=None, decimal=2):
    """Format bytes into human-readable string."""
    bytes_val = int(bytes_val)
    
    if unit:
        unit = unit.upper()
        units = {'B': 1, 'KB': 1024, 'MB': 1024**2, 'GB': 1024**3, 'TB': 1024**4}
        if unit in units:
            value = bytes_val / units[unit]
            return f"{value:.{decimal}f} {unit}"
    
    for unit_name, divisor in [('TB', 1024**4), ('GB', 1024**3), ('MB', 1024**2), ('KB', 1024)]:
        if bytes_val >= divisor:
            value = bytes_val / divisor
            return f"{value:.{decimal}f} {unit_name}"
    
    return f"{bytes_val} B"


def main():
    parser = argparse.ArgumentParser(
        description='Convert and format byte sizes',
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog='Examples:\n'
               '  bytes-format 1024          # Convert 1024 bytes\n'
               '  bytes-format "2.5 GB"      # Parse and format\n'
               '  bytes-format 5000000 -u MB # Convert to specific unit\n'
    )
    parser.add_argument('value', help='Byte value with optional unit (e.g., 1024, "5 GB", "2.5MB")')
    parser.add_argument('-u', '--unit', choices=['B', 'KB', 'MB', 'GB', 'TB'],
                        help='Output unit (default: auto)')
    parser.add_argument('-d', '--decimal', type=int, default=2,
                        help='Decimal places (default: 2)')
    parser.add_argument('-a', '--all', action='store_true',
                        help='Show all unit conversions')
    
    args = parser.parse_args()
    
    try:
        bytes_val = parse_bytes(args.value)
        
        if args.all:
            print(f"Bytes: {bytes_val}")
            print(f"KB: {bytes_val / 1024:.{args.decimal}f}")
            print(f"MB: {bytes_val / (1024**2):.{args.decimal}f}")
            print(f"GB: {bytes_val / (1024**3):.{args.decimal}f}")
            print(f"TB: {bytes_val / (1024**4):.{args.decimal}f}")
        else:
            result = format_bytes(bytes_val, args.unit, args.decimal)
            print(result)
        
        return 0
    except ValueError as e:
        print(f"Error: {e}", file=sys.stderr)
        return 1


if __name__ == '__main__':
    sys.exit(main())