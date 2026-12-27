import os

import pandas as pd

from utils.data_processor import PROCESSED_PATH


def load_processed_data(file_path=PROCESSED_PATH):
    """
    Loads the pre-processed Vahan vehicle registration data from a CSV file.

    Returns:
        pd.DataFrame: The loaded DataFrame, or an empty DataFrame if the file is not found.
    """
    if not os.path.exists(file_path):
        print(f"Error: Processed data file not found at {file_path}. "
              "Please run the data generation and processing scripts first.")
        return pd.DataFrame()

    return pd.read_csv(file_path, parse_dates=['Date'])
