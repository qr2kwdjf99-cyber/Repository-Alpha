#!/usr/bin/env python3
"""
Date Format Converter: dd/mm/yyyy to mm/dd/yyyy
"""

from datetime import datetime


def convert_date_format(date_string):
    """
    Convert date from dd/mm/yyyy format to mm/dd/yyyy format.

    Args:
        date_string (str): Date in dd/mm/yyyy format

    Returns:
        str: Date in mm/dd/yyyy format

    Raises:
        ValueError: If date_string is not in valid dd/mm/yyyy format
    """
    try:
        # Parse the date from dd/mm/yyyy format
        date_obj = datetime.strptime(date_string, "%d/%m/%Y")

        # Format it as mm/dd/yyyy
        return date_obj.strftime("%m/%d/%Y")
    except ValueError as e:
        raise ValueError(f"Invalid date format. Expected dd/mm/yyyy, got: {date_string}") from e


def main():
    """Example usage of the date converter."""
    # Example conversions
    examples = [
        "25/12/2023",  # Christmas
        "01/01/2024",  # New Year
        "15/08/2024",  # Random date
    ]

    print("Date Format Conversion: dd/mm/yyyy → mm/dd/yyyy\n")
    print(f"{'Input (dd/mm/yyyy)':<20} {'Output (mm/dd/yyyy)':<20}")
    print("-" * 40)

    for date in examples:
        converted = convert_date_format(date)
        print(f"{date:<20} {converted:<20}")


if __name__ == "__main__":
    main()
