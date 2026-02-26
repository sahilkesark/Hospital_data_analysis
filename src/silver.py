import pandas as pd
from pathlib import Path
import logging

def clean_dataframe(df):
    logging.info("Cleaning dataframe started")

    # Standardize column names
    df.columns = df.columns.str.strip().str.lower().str.replace(" ", "_")

    # Drop duplicate rows
    before = len(df)
    df = df.drop_duplicates()
    after = len(df)
    logging.info(f"Removed {before - after} duplicate rows")

    # Handle missing values
    df = df.fillna("Unknown")

    # Convert timestamp column if exists
    if "timestamp" in df.columns:
        df["timestamp"] = pd.to_datetime(df["timestamp"], errors="coerce")
        logging.info("Converted timestamp column")

    logging.info("Cleaning dataframe completed")
    return df


def run_silver_layer():
    logging.info("Starting Silver Layer")

    bronze_path = Path("bronze")
    silver_path = Path("silver")
    silver_path.mkdir(exist_ok=True)

    files = ["ehr.csv", "vitals.csv", "labs.csv"]

    for file in files:
        try:
            input_file = bronze_path / file
            output_file = silver_path / file

            if not input_file.exists():
                logging.warning(f"{file} not found in Bronze layer")
                continue

            df = pd.read_csv(input_file)
            df = clean_dataframe(df)

            df.to_csv(output_file, index=False)
            logging.info(f"{file} processed and saved to Silver layer")

        except Exception as e:
            logging.error(f"Error processing {file} in Silver layer: {e}")

    logging.info("Silver Layer Completed")