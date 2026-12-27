import pandas as pd
import streamlit as st


def create_filters(df):
    """
    Creates the Streamlit sidebar filters for the dashboard.
    """
    st.sidebar.header("Dashboard Filters")

    min_date = df['Date'].min().date()
    max_date = df['Date'].max().date()

    dates = st.sidebar.date_input(
        "Select Date Range",
        value=(min_date, max_date),
        min_value=min_date,
        max_value=max_date
    )
    # While the user is still picking, date_input returns only the start date.
    start_date = dates[0] if dates else min_date
    end_date = dates[1] if len(dates) > 1 else max_date
    date_range = (pd.to_datetime(start_date), pd.to_datetime(end_date))

    all_manufacturers = sorted(df['Manufacturer'].unique().tolist())
    selected_manufacturers = st.sidebar.multiselect(
        "Select Manufacturer(s)",
        options=all_manufacturers,
        default=all_manufacturers
    )

    all_vehicle_types = sorted(df['Vehicle_Type'].unique().tolist())
    selected_vehicle_types = st.sidebar.multiselect(
        "Select Vehicle Type(s)",
        options=all_vehicle_types,
        default=all_vehicle_types
    )

    return date_range, selected_manufacturers, selected_vehicle_types
