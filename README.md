# Date Format Converter

A Python utility to convert dates from dd/mm/yyyy format to mm/dd/yyyy format.

## Usage

### As a Module

```python
from date_converter import convert_date_format

# Convert a single date
date = "25/12/2023"
converted = convert_date_format(date)
print(converted)  # Output: 12/25/2023
```

### Run Examples

```bash
python date_converter.py
```

## Function Reference

### `convert_date_format(date_string)`

Converts a date from dd/mm/yyyy format to mm/dd/yyyy format.

**Parameters:**
- `date_string` (str): Date in dd/mm/yyyy format

**Returns:**
- str: Date in mm/dd/yyyy format

**Raises:**
- ValueError: If the input is not in valid dd/mm/yyyy format

## Examples

```python
convert_date_format("25/12/2023")  # Returns "12/25/2023"
convert_date_format("01/01/2024")  # Returns "01/01/2024"
convert_date_format("15/08/2024")  # Returns "08/15/2024"
```
