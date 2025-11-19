# CSV to Excel Converter - Task 3

A command-line tool to convert CSV files to Excel (.xlsx) format with data cleaning and normalization features.

## Files in this folder

- `csv_to_excel_converter.py` - Main converter script
- `sample_data.csv` - Sample CSV data for testing
- `output.xlsx` - Sample converted Excel file

## Features

- Convert CSV files to Excel format
- Handle missing values with multiple strategies
- Normalize column names (remove spaces, special characters)
- Parse date/time columns automatically
- Command-line interface with customizable options
- Logging and error handling

## Requirements

- Python 3.6+
- pandas
- openpyxl

## Installation

Install required packages:
```bash
pip install pandas openpyxl
```

## Usage

Basic conversion:
```bash
python csv_to_excel_converter.py sample_data.csv
```

With custom output path:
```bash
python csv_to_excel_converter.py sample_data.csv -o my_output.xlsx
```

Handle missing values:
```bash
# Fill missing values with empty strings (default)
python csv_to_excel_converter.py sample_data.csv --fill-missing empty

# Drop rows with missing values
python csv_to_excel_converter.py sample_data.csv --fill-missing drop

# Fill numeric missing values with mean, others with empty strings
python csv_to_excel_converter.py sample_data.csv --fill-missing mean
```

## How It Works

1. Reads the input CSV file using pandas
2. Cleans and normalizes data:
   - Fills or handles missing values based on selected strategy
   - Normalizes column names (removes spaces, replaces with underscores)
   - Parses date/time columns automatically
3. Exports cleaned data to Excel format using openpyxl

## Options

- `input_file`: Path to the input CSV file (required)
- `-o, --output`: Path to the output Excel file (optional, defaults to input name with .xlsx extension)
- `--fill-missing`: Strategy for handling missing values:
  - `empty`: Fill with empty strings (default)
  - `drop`: Remove rows with any missing values
  - `mean`: Fill numeric columns with mean, others with empty strings

## License

MIT License
