import os

import numpy as np
import pandas as pd

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
RAW_PATH = os.path.join(ROOT, 'data', 'raw', 'vahan_data_raw.csv')
PROCESSED_PATH = os.path.join(ROOT, 'data', 'processed', 'vahan_data_processed.csv')
GROUP_COLS = ['Manufacturer', 'Vehicle_Type']


def calculate_growth_metrics(df):
    """
    Adds YoY (12-month) and QoQ (3-month) growth per manufacturer and vehicle type.
    shortcut: assumes one row per month with no gaps; resample per group if real data has gaps.
    """
    if df.empty:
        return df

    df = df.sort_values(GROUP_COLS + ['Date']).reset_index(drop=True)
    registrations = df.groupby(GROUP_COLS)['Registrations']
    df['YoY_Growth'] = registrations.pct_change(periods=12)
    df['QoQ_Growth'] = registrations.pct_change(periods=3)
    return df


def calculate_total_growth(df, end_date):
    """
    Returns (yoy, qoq) growth of the combined registrations in df for the month at end_date.
    Pass df filtered by manufacturer/vehicle type but NOT by start date, so the
    12- and 3-month look-backs can reach before the selected range.
    """
    monthly = df.groupby('Date')['Registrations'].sum().loc[:end_date]
    if monthly.empty:
        return np.nan, np.nan
    return monthly.pct_change(periods=12).iloc[-1], monthly.pct_change(periods=3).iloc[-1]


def calculate_market_share(df):
    """Calculates each manufacturer's share (%) of the registrations in df."""
    total_registrations = df['Registrations'].sum()
    if df.empty or total_registrations == 0:
        return pd.DataFrame()

    market_share_df = df.groupby('Manufacturer')['Registrations'].sum().reset_index()
    market_share_df['Market_Share'] = market_share_df['Registrations'] / total_registrations * 100
    return market_share_df.sort_values(by='Market_Share', ascending=False)


def process_vahan_data(raw_data_path=RAW_PATH):
    """Loads raw data and adds growth metrics."""
    try:
        df = pd.read_csv(raw_data_path, parse_dates=['Date'])
    except FileNotFoundError:
        print(f"Error: Raw data file not found at {raw_data_path}.")
        return pd.DataFrame()
    return calculate_growth_metrics(df)


def main():
    if not os.path.exists(RAW_PATH):
        print(f"Raw data file not found at {RAW_PATH}. Please run scripts/generate_synthetic_data.py first.")
        return

    print("Processing raw data...")
    processed_df = process_vahan_data()
    if processed_df.empty:
        print("Processing failed. No data to save.")
        return

    os.makedirs(os.path.dirname(PROCESSED_PATH), exist_ok=True)
    processed_df.to_csv(PROCESSED_PATH, index=False)
    print(f"Processed data saved to {PROCESSED_PATH}")


if __name__ == "__main__":
    main()
