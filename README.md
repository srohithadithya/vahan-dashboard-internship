# **Vahan Dashboard**

## **Project Objective**

The objective of this project is to build a simple, interactive dashboard focused on vehicle registration data from an investor's perspective. The dashboard is built using Python with the Streamlit framework and is designed to be clean and investor-friendly. The core functionality includes visualizing Year-over-Year (YoY) and Quarter-over-Quarter (QoQ) growth for vehicle registrations.

## **Features**

This dashboard includes the following key features:

* **Interactive Filters**: Users can select a date range and filter data by specific vehicle categories (2W/3W/4W) and manufacturers.

* **Key Performance Indicators (KPIs)**: Prominent cards display overall total registrations, total YoY growth, total QoQ growth, and the top-performing manufacturer for the selected period.  
* **Trend Analysis**: A line graph shows monthly vehicle registration trends over time for different manufacturers, allowing for easy comparison.

* **Growth Visualization**: Bar charts provide a clear view of YoY and QoQ growth rates for each manufacturer, helping to identify top performers and laggards.

* **Market Share Analysis**: A pie chart visualizes the market share of each manufacturer for the selected date range.

## **Technical Stack**

* **Language**: Python 3.12  
* **Dashboard Framework**: Streamlit  
* **Data Processing**: Pandas  
* **Visualization**: Plotly  
* **Version Control**: Git/GitHub

## **Project Structure**

```
app.py                      # Streamlit dashboard (entry point)
scripts/scrape_vahan_data.py  # generates the synthetic raw dataset (fixed seed)
utils/data_processor.py     # growth + market-share calculations; run it to build the processed CSV
utils/data_loader.py        # loads the processed CSV
utils/visualizer.py         # Plotly chart builders
utils/ui_components.py      # sidebar filters
data/raw/, data/processed/  # raw and processed CSVs
tests/                      # pytest tests for the calculations
```

## **Setup Instructions**

1. **Clone the repository**

   ```bash
   git clone https://github.com/srohithadithya/vahan-dashboard-internship.git
   cd vahan-dashboard-internship
   ```

2. **Create and activate a virtual environment**

   ```bash
   python -m venv venv
   # Windows
   .\venv\Scripts\activate
   # macOS/Linux
   source venv/bin/activate
   ```

3. **Install dependencies**

   ```bash
   pip install -r requirements.txt
   ```

4. **(Optional) Regenerate the data.** The processed data is already committed, so you can skip this. A public download is not available from the Vahan Dashboard, so `scrape_vahan_data.py` generates a synthetic dataset with the same structure.

   ```bash
   python scripts/scrape_vahan_data.py
   python utils/data_processor.py
   ```

5. **Run the dashboard** (opens at http://localhost:8501)

   ```bash
   streamlit run app.py
   ```

6. **Run the tests**

   ```bash
   python -m pytest
   ```

## **How the Metrics Are Calculated**

* **YoY / QoQ growth (KPI cards)**: combined registrations for the selected manufacturers and vehicle types in the last month of the date range, compared with 12 / 3 months earlier. Look-backs may reach before the start date.
* **Growth bar charts**: each manufacturer and vehicle type's growth in the last month of the selected range.
* **Market share**: each manufacturer's share of registrations within the selected filters and date range.

## **Data Assumptions**

* **Data Source**: The data is assumed to be a public dataset from the Vahan Dashboard, as required by the assignment.

* **Synthetic Data**: Due to the unavailability of a direct download link, the dataset used in this project is synthetically generated to simulate real-world vehicle registration data. The script scripts/scrape_vahan_data.py creates this data.  
* **Monthly Granularity**: The synthetic data is generated with a monthly frequency, which is sufficient for calculating both Year-over-Year (YoY) and Quarter-over-Quarter (QoQ) growth.  
* **Registration Count**: The Registrations column is assumed to represent the total number of vehicles registered for a given manufacturer, vehicle type, and month.

## **Feature Roadmap**

If this project were to be continued, the following features would be considered:

* **Live Data Integration**: Replace the synthetic data with a real-time data source by implementing a proper web scraping solution or an API call to the Vahan Dashboard.  
* **Geographical Analysis**: Add a map visualization to show vehicle registrations and growth by state or district.  
* **Advanced Analytics**: Incorporate a simple forecasting model to predict future registration trends, providing additional investment insights.  
* **Enhanced UI/UX**: Introduce custom theming, improved responsiveness for different screen sizes, and more detailed tooltips for all visualizations.  
* **User Authentication**: Implement a simple login system to protect the dashboard if it were to contain more sensitive data.
