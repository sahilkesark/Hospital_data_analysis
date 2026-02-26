__all__ = ["run_bronze_layer"]
import pandas as pd
from pathlib import Path
import logging

def run_bronze_layer():
    data_path = Path("data")
    bronze_path = Path("bronze")
    bronze_path.mkdir(exist_ok=True)

    files = ["ehr.csv", "vitals.csv", "labs.csv"]

    for file in files:
        input_file = data_path / file
        output_file = bronze_path / file

        if input_file.exists():
            df = pd.read_csv(input_file)
            df.to_csv(output_file, index=False)
            logging.info(f"Bronze layer: Copied {file}")
        else:
            logging.warning(f"{file} not found in data folder")

    logging.info("Bronze layer completed")