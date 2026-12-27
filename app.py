import pandas as pd
import streamlit as st

from utils.data_loader import load_processed_data
from utils.data_processor import calculate_market_share, calculate_total_growth
from utils.ui_components import create_filters
from utils.visualizer import create_growth_bar_chart, create_market_share_pie_chart, create_trend_chart

st.set_page_config(
    page_title="Vahan Dashboard for Investors",
    layout="wide",
    initial_sidebar_state="expanded"
)

st.title("Vehicle Registration Dashboard")
st.markdown("A data-driven dashboard for investors to analyze vehicle registration trends, built using Streamlit.")


@st.cache_data
def get_data():
    return load_processed_data()


def format_pct(value):
    return "N/A" if pd.isna(value) else f"{value:.2%}"


data = get_data()

if data.empty:
    st.warning("Data could not be loaded. Please ensure the data generation and processing scripts have been run.")
    st.stop()

date_range, selected_manufacturers, selected_vehicle_types = create_filters(data)

# Keep full history for the selection so growth look-backs can reach before the start date.
selected_data = data[
    data['Manufacturer'].isin(selected_manufacturers) &
    data['Vehicle_Type'].isin(selected_vehicle_types)
]
filtered_data = selected_data[selected_data['Date'].between(*date_range)]

if filtered_data.empty:
    st.warning("No data available for the selected filters.")
    st.stop()

st.header("Key Investor Insights")
st.subheader("Performance Overview")

latest_month = filtered_data['Date'].max()
yoy_growth_total, qoq_growth_total = calculate_total_growth(selected_data, latest_month)
top_manufacturer = filtered_data.groupby('Manufacturer')['Registrations'].sum().idxmax()

col1, col2, col3, col4 = st.columns(4)
col1.metric("Total Registrations", f"{filtered_data['Registrations'].sum():,}", border=True,
            help="Sum of registrations for the selected filters and date range.")
col2.metric("Overall YoY Growth", format_pct(yoy_growth_total), border=True,
            help=f"Combined registrations in {latest_month:%b %Y} vs the same month a year earlier.")
col3.metric("Overall QoQ Growth", format_pct(qoq_growth_total), border=True,
            help=f"Combined registrations in {latest_month:%b %Y} vs three months earlier.")
col4.metric("Top Manufacturer", top_manufacturer, border=True,
            help="Manufacturer with the most registrations in the selected range.")

st.markdown("---")

st.subheader("Registration Trends Over Time")
trend_chart = create_trend_chart(filtered_data, "Monthly Vehicle Registrations", 'Registrations', 'Number of Registrations')
st.plotly_chart(trend_chart, use_container_width=True)

st.subheader("Growth Analysis")
growth_col1, growth_col2 = st.columns(2)

with growth_col1:
    yoy_chart = create_growth_bar_chart(filtered_data, "Year-over-Year Growth by Manufacturer", 'YoY_Growth')
    st.plotly_chart(yoy_chart, use_container_width=True)

with growth_col2:
    qoq_chart = create_growth_bar_chart(filtered_data, "Quarter-over-Quarter Growth by Manufacturer", 'QoQ_Growth')
    st.plotly_chart(qoq_chart, use_container_width=True)

st.subheader("Market Share Analysis")
market_share_df = calculate_market_share(filtered_data)
market_share_chart = create_market_share_pie_chart(market_share_df, date_range)
st.plotly_chart(market_share_chart, use_container_width=True)
