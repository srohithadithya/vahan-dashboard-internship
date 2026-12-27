import pandas as pd
import streamlit as st

from utils.data_loader import load_processed_data
from utils.data_processor import calculate_market_share, calculate_total_growth
from utils.ui_components import create_filters
from utils.visualizer import (VEHICLE_COLORS, create_growth_bar_chart, create_market_share_chart,
                              create_trend_chart, manufacturer_colors)

st.set_page_config(
    page_title="Vahan Dashboard for Investors",
    page_icon="🚗",
    layout="wide",
    initial_sidebar_state="expanded"
)


@st.cache_data
def get_data():
    return load_processed_data()


def format_pct(value):
    return "N/A" if pd.isna(value) else f"{value:+.1%}"


data = get_data()

st.title("Vehicle Registration Dashboard")

if data.empty:
    st.warning("Data could not be loaded. Please ensure the data generation and processing scripts have been run.")
    st.stop()

st.caption(f"Investor view of monthly vehicle registrations · {data['Date'].min():%b %Y} – "
           f"{data['Date'].max():%b %Y} · synthetic data modelled on the Vahan Dashboard")

date_range, selected_manufacturers, selected_vehicle_types = create_filters(data)
colors = manufacturer_colors(data)  # from the full dataset, so filters never repaint lines

# Keep full history for the selection so growth look-backs can reach before the start date.
selected_data = data[
    data['Manufacturer'].isin(selected_manufacturers) &
    data['Vehicle_Type'].isin(selected_vehicle_types)
]
filtered_data = selected_data[selected_data['Date'].between(*date_range)]

if filtered_data.empty:
    st.info("No data for the selected filters. Pick at least one manufacturer and vehicle type in the sidebar.")
    st.stop()

latest_month = filtered_data['Date'].max()
yoy_growth_total, qoq_growth_total = calculate_total_growth(selected_data, latest_month)
top_manufacturer = filtered_data.groupby('Manufacturer')['Registrations'].sum().idxmax()

col1, col2, col3, col4 = st.columns(4)
col1.metric("Total Registrations", f"{filtered_data['Registrations'].sum():,}", border=True,
            help="Sum of registrations for the selected filters and date range.")
col2.metric("YoY Growth", format_pct(yoy_growth_total), border=True,
            help=f"Combined registrations in {latest_month:%b %Y} vs the same month a year earlier.")
col3.metric("QoQ Growth", format_pct(qoq_growth_total), border=True,
            help=f"Combined registrations in {latest_month:%b %Y} vs three months earlier.")
col4.metric("Top Manufacturer", top_manufacturer, border=True,
            help="Manufacturer with the most registrations in the selected range.")

with st.container(border=True):
    group_by = st.segmented_control("Group trend by", ["Manufacturer", "Vehicle Type"],
                                    default="Manufacturer", label_visibility="collapsed")
    group_col = 'Vehicle_Type' if group_by == "Vehicle Type" else 'Manufacturer'
    trend_colors = VEHICLE_COLORS if group_col == 'Vehicle_Type' else colors
    st.plotly_chart(create_trend_chart(filtered_data, trend_colors, group_col), use_container_width=True)

growth_col1, growth_col2 = st.columns(2)
with growth_col1, st.container(border=True):
    st.plotly_chart(create_growth_bar_chart(filtered_data, "Year-over-year growth", 'YoY_Growth'),
                    use_container_width=True)
with growth_col2, st.container(border=True):
    st.plotly_chart(create_growth_bar_chart(filtered_data, "Quarter-over-quarter growth", 'QoQ_Growth'),
                    use_container_width=True)

with st.container(border=True):
    market_share_df = calculate_market_share(filtered_data)
    st.plotly_chart(create_market_share_chart(market_share_df, colors, date_range), use_container_width=True)

with st.expander("View filtered data"):
    st.dataframe(
        filtered_data.sort_values(['Date', 'Manufacturer'], ascending=[False, True]),
        hide_index=True,
        use_container_width=True,
        column_config={
            'Date': st.column_config.DateColumn(format="MMM YYYY"),
            'Vehicle_Type': 'Vehicle Type',
            'Registrations': st.column_config.NumberColumn(format="localized"),
            'YoY_Growth': st.column_config.NumberColumn('YoY Growth', format="percent"),
            'QoQ_Growth': st.column_config.NumberColumn('QoQ Growth', format="percent"),
        },
    )
