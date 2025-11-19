import pandas as pd
import argparse
import logging
import sys
import os
from pathlib import Path


def setup_logging():
    logging.basicConfig(
        level=logging.INFO,
        format='%(asctime)s - %(levelname)s - %(message)s',
        handlers=[
            logging.StreamHandler(sys.stdout)
        ]
    )


def convert_csv_to_excel(input_file, output_file=None, fill_missing='empty'):
    try:
        logging.info(f"Reading CSV file: {input_file}")
        
        if not os.path.exists(input_file):
            raise FileNotFoundError(f"Input file '{input_file}' not found.")
        
        df = pd.read_csv(input_file)
        logging.info(f"Successfully loaded {len(df)} rows and {len(df.columns)} columns")
        
        logging.info("Processing data...")
        
        if fill_missing == 'empty':
            df = df.fillna('')
        elif fill_missing == 'drop':
            original_rows = len(df)
            df = df.dropna()
            logging.info(f"Dropped {original_rows - len(df)} rows with missing values")
        elif fill_missing == 'mean':
            for col in df.select_dtypes(include=['number']).columns:
                df[col] = df[col].fillna(df[col].mean())
            df = df.fillna('')
        
        logging.info("Renaming columns (removing spaces and special characters)")
        df.columns = [col.strip().replace(' ', '_').replace('-', '_') for col in df.columns]
        
        logging.info("Parsing dates")
        for col in df.columns:
            if 'date' in col.lower() or 'time' in col.lower():
                try:
                    # Try to convert to datetime, if it fails, leave as is
                    df[col] = pd.to_datetime(df[col], errors='coerce')
                except Exception:
                    pass
        
        if output_file is None:
            output_file = input_file.replace('.csv', '.xlsx')
        
        logging.info(f"Saving to Excel file: {output_file}")
        df.to_excel(output_file, index=False, engine='openpyxl')
        logging.info("Conversion completed successfully!")
        
        return True
        
    except FileNotFoundError as e:
        logging.error(f"File error: {e}")
        return False
    except pd.errors.EmptyDataError:
        logging.error("CSV file is empty")
        return False
    except pd.errors.ParserError as e:
        logging.error(f"Error parsing CSV: {e}")
        return False
    except Exception as e:
        logging.error(f"Unexpected error: {e}")
        return False


def main():
    parser = argparse.ArgumentParser(description='Convert CSV to Excel with data cleaning')
    parser.add_argument('input_file', help='Path to input CSV file')
    parser.add_argument('-o', '--output', help='Path to output Excel file (default: same name as input)')
    parser.add_argument('--fill-missing', choices=['empty', 'drop', 'mean'], 
                        default='empty', help='How to handle missing values (default: empty)')
    
    args = parser.parse_args()
    
    setup_logging()
    
    if not args.input_file.endswith('.csv'):
        logging.error("Input file must be a CSV file")
        sys.exit(1)
    
    success = convert_csv_to_excel(args.input_file, args.output, args.fill_missing)
    
    if success:
        sys.exit(0)
    else:
        sys.exit(1)


if __name__ == '__main__':
    main()
