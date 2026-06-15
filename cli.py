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
    if isinstance(bytes_val, str):
        bytes_val = parse_bytes(bytes_val)
    
    if bytes_val < 0:
        raise ValueError("Byte value cannot be negative")
    
    if unit:
        unit = unit.upper()
        units = {
            'B': 1,
            'KB': 1024, 'KIB': 1024,
            'MB': 1024**2, 'MIB': 1024**2,
            'GB': 1024**3, 'GIB': 1024**3,
            'TB': 1024**4, 'TIB': 1024**4,
        }
        if unit not in units:
            raise ValueError(f"Invalid unit: {unit}")
        
        value = bytes_val / units[unit]
        return f"{value:.{decimal}f} {unit}"
    
    # Auto-select appropriate unit
    units_list = [
        (1024**4, 'TB'),
        (1024**3, 'GB'),
        (1024**2, 'MB'),
        (1024, 'KB'),
        (1, 'B')
    ]
    
    for threshold, unit_name in units_list:
        if bytes_val >= threshold:
            value = bytes_val / threshold
            if unit_name == 'B':
                return f"{int(value)} B"
            return f"{value:.{decimal}f} {unit_name}"
    
    return f"{bytes_val} B"


def main() -> int:
    """Main CLI entry point."""
    parser = argparse.ArgumentParser(
        description='Parse and format byte sizes with units',
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog='Examples:\n'
               '  bytes-format 1024          # Output: 1.00 KB\n'
               '  bytes-format 1.5GB         # Output: 1.50 GB\n'
               '  bytes-format 2048 --unit MB # Output: 0.00 MB'
    )
    parser.add_argument('value', type=str, help='Byte value to format (e.g., 1024, 1.5GB, 2MB)')
    parser.add_argument('--unit', '-u', type=str, help='Target unit (B, KB, MB, GB, TB)')
    parser.add_argument('--decimal', '-d', type=int, default=2, help='Number of decimal places (default: 2)')
    
    args = parser.parse_args()
    
    try:
        result = format_bytes(args.value, unit=args.unit, decimal=args.decimal)
        print(result)
        return 0
    except ValueError as e:
        print(f"Error: {e}", file=sys.stderr)
        return 1


if __name__ == '__main__':
    sys.exit(main())
