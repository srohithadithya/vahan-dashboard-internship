<div align="center">

# 🚗 Vahan Vehicle Registration Dashboard

**An investor-focused analytics dashboard for India's vehicle registration trends**

Track registrations, Year-over-Year and Quarter-over-Quarter growth, and market share across manufacturers and vehicle categories, all from one interactive screen.

![Python](https://img.shields.io/badge/Python-3.12-3776AB?logo=python&logoColor=white)
![Streamlit](https://img.shields.io/badge/Streamlit-1.46%2B-FF4B4B?logo=streamlit&logoColor=white)
![pandas](https://img.shields.io/badge/pandas-2.x-150458?logo=pandas&logoColor=white)
![Plotly](https://img.shields.io/badge/Plotly-5%2B-3F4F75?logo=plotly&logoColor=white)
![pytest](https://img.shields.io/badge/tested_with-pytest-0A9EDC?logo=pytest&logoColor=white)

[Overview](#-overview) •
[Features](#-features) •
[Quick Start](#-quick-start) •
[Architecture](#-architecture) •
[Metrics](#-how-the-metrics-are-calculated) •
[Roadmap](#-roadmap)

</div>

---

## 📌 Overview

Vehicle registrations are a leading indicator for the automotive sector: they show which manufacturers are gaining ground, which segments are growing, and where demand is cooling. This dashboard turns monthly registration data, modelled on the public [Vahan Dashboard](https://vahan.parivahan.gov.in/vahan4dashboard/) published by India's Ministry of Road Transport & Highways, into answers to the questions an investor actually asks:

- **Who is leading?** Total volume and market share by manufacturer.
- **Who is growing?** YoY and QoQ growth, per manufacturer and per vehicle category.
- **How is the market moving?** Monthly trends over any date range you choose.

Every chart and KPI responds to the sidebar filters, so you can go from the whole market to a single manufacturer's 4W business in two clicks.

> [!NOTE]
> The Vahan Dashboard does not offer a public bulk download, so this project ships with a **synthetic dataset** that has the same structure as the real data. See [Data](#-data) for details.

---

## ✨ Features

<table>
  <tr>
    <td width="33%" valign="top">
      <h3>🎛️ Interactive Filters</h3>
      Narrow every view by <b>date range</b>, <b>manufacturer</b> and <b>vehicle category</b> (2W / 3W / 4W) from the sidebar.
    </td>
    <td width="33%" valign="top">
      <h3>📊 KPI Cards</h3>
      Total registrations, overall YoY growth, overall QoQ growth and the top manufacturer, each with a tooltip explaining exactly what it measures.
    </td>
    <td width="33%" valign="top">
      <h3>📈 Trend Analysis</h3>
      Monthly registration lines with a unified hover. Toggle between grouping by <b>manufacturer</b> or <b>vehicle type</b>.
    </td>
  </tr>
  <tr>
    <td width="33%" valign="top">
      <h3>🚀 Growth Comparison</h3>
      Side-by-side YoY and QoQ bar charts for the latest month in range, coloured by vehicle category, to spot leaders and laggards.
    </td>
    <td width="33%" valign="top">
      <h3>🏆 Market Share</h3>
      Each manufacturer's share of registrations within the current filters and date range.
    </td>
    <td width="33%" valign="top">
      <h3>✅ Tested Calculations</h3>
      The growth and market-share logic is covered by <code>pytest</code> tests, including order-independence and filter handling.
    </td>
  </tr>
</table>

### Dashboard layout

| Section | What it shows | Answers |
|---|---|---|
| **Performance Overview** | 4 KPI cards | How big is the selection, and is it growing? |
| **Registration Trends** | Line chart by manufacturer or vehicle type | How has volume moved month to month? |
| **Growth Analysis** | YoY and QoQ bar charts | Who grew or shrank most in the latest month? |
| **Market Share** | Ranked horizontal bar chart | Who dominates the selected segment and period? |
| **View filtered data** | Expandable table | What are the exact numbers behind the charts? |

---

## ⚡ Quick Start

**Prerequisites:** Python 3.12 (3.10+ should work) and Git.

```bash
# 1. Clone
git clone https://github.com/srohithadithya/vahan-dashboard-internship.git
cd vahan-dashboard-internship

# 2. Create and activate a virtual environment
python -m venv venv
.\venv\Scripts\activate        # Windows
source venv/bin/activate       # macOS / Linux

# 3. Install dependencies
pip install -r requirements.txt

# 4. Launch
streamlit run app.py
```

The dashboard opens at **http://localhost:8501**. The processed dataset is already committed, so no data preparation is needed.

### Regenerating the data (optional)

```bash
python scripts/generate_synthetic_data.py   # writes data/raw/vahan_data_raw.csv
python utils/data_processor.py        # writes data/processed/vahan_data_processed.csv
```

The generator uses a fixed random seed, so it produces the same numbers every time. Its date range runs from January 2022 to the current month, so a fresh run covers more months than the committed data.

---

## 🏗️ Architecture

The project is a small three-stage pipeline: **generate → process → visualize**. Heavy work happens offline; the dashboard only loads a ready-made CSV and filters it.

```mermaid
flowchart LR
    A["scripts/generate_synthetic_data.py<br/>synthetic generator"] -->|raw CSV| B["utils/data_processor.py<br/>adds YoY / QoQ growth"]
    B -->|processed CSV| C["utils/data_loader.py<br/>cached load"]
    C --> D["app.py<br/>Streamlit app"]
    E["utils/ui_components.py<br/>sidebar filters"] --> D
    F["utils/visualizer.py<br/>Plotly charts"] --> D
    B -. "total growth + market share<br/>at runtime" .-> D
```

### Project structure

```
vahan-dashboard-internship/
├── app.py                          # Streamlit entry point: layout, KPIs, charts
├── requirements.txt
├── .streamlit/
│   └── config.toml                 # Light theme (colours, radius, font)
├── scripts/
│   └── generate_synthetic_data.py  # Generates the synthetic raw dataset (seeded)
├── utils/
│   ├── data_processor.py           # Growth + market-share logic; CLI to build processed CSV
│   ├── data_loader.py              # Loads the processed CSV
│   ├── ui_components.py            # Sidebar filters
│   └── visualizer.py               # Plotly chart builders
├── data/
│   ├── raw/                        # Raw monthly registrations
│   ├── processed/                  # Raw data + growth columns (read by the app)
│   └── assumptions.txt             # Assumptions behind the synthetic data
└── tests/
    └── test_data_processor.py      # pytest tests for the calculations
```

### Module responsibilities

| Module | Responsibility | Key functions |
|---|---|---|
| `app.py` | Page layout, filtering, wiring KPIs to charts | `get_data()` (cached) |
| `utils/data_processor.py` | All numeric logic, plus the processing CLI | `calculate_growth_metrics`, `calculate_total_growth`, `calculate_market_share` |
| `utils/data_loader.py` | Read the processed CSV and parse dates | `load_processed_data` |
| `utils/ui_components.py` | Sidebar widgets and their return values | `create_filters` |
| `utils/visualizer.py` | Plotly figures, with empty-data fallbacks | `create_trend_chart`, `create_growth_bar_chart`, `create_market_share_chart`, `style_figure` |

### Tech stack

| Layer | Technology | Why |
|---|---|---|
| UI | **Streamlit** | Python-only dashboards with built-in widgets, caching and theming |
| Data | **pandas** | Grouped time-series operations (`groupby` + `pct_change`) |
| Charts | **Plotly Express** | Interactive, hoverable charts with very little code |
| Tests | **pytest** | Simple, readable unit tests |

---

## 🧮 How the Metrics Are Calculated

| Metric | Formula | Scope |
|---|---|---|
| **Total Registrations** | Σ registrations | Selected manufacturers, categories and date range |
| **Overall YoY Growth** | (R<sub>m</sub> ÷ R<sub>m−12</sub>) − 1 | Combined registrations of the selection in the **last month** of the range (m) |
| **Overall QoQ Growth** | (R<sub>m</sub> ÷ R<sub>m−3</sub>) − 1 | Same as above, against 3 months earlier |
| **Top Manufacturer** | argmax of Σ registrations | Selected filters and date range |
| **Growth bars** | Same formulas, per manufacturer and category | Last month of the range |
| **Market Share** | manufacturer Σ ÷ total Σ × 100 | Selected filters and date range |

> [!TIP]
> Growth look-backs can reach **before** the start date you pick. If you select Jan–Jun 2024, June's YoY is still compared with June 2023. Growth shows **N/A** only when the dataset itself has less than 12 (or 3) months of history before the end month.

Growth is computed per *(manufacturer, vehicle category)* series after sorting by date, so the order of rows in the CSV does not affect the results.

---

## 🗂️ Data

### Schema (`data/processed/vahan_data_processed.csv`)

| Column | Type | Description |
|---|---|---|
| `Date` | date | First day of the month |
| `Manufacturer` | string | e.g. Maruti Suzuki, Honda, Bajaj Auto |
| `Vehicle_Type` | string | `2W`, `3W` or `4W` |
| `Registrations` | int | Vehicles registered that month |
| `YoY_Growth` | float | Growth vs 12 months earlier, for this manufacturer and category |
| `QoQ_Growth` | float | Growth vs 3 months earlier, for this manufacturer and category |

### Coverage

| | |
|---|---|
| **Period** | January 2022 – August 2025, monthly |
| **Categories** | 2W (Honda, Hero MotoCorp, TVS, Bajaj Auto) · 3W (Bajaj Auto, Piaggio, Mahindra) · 4W (Maruti Suzuki, Hyundai, Tata Motors, Mahindra) |
| **Rows** | 484 (11 manufacturer–category series × 44 months) |

### Assumptions

- **Synthetic values.** Registrations are random integers within a realistic range per category: 2W 100k–300k, 4W 50k–150k, 3W 5k–20k. They contain no real trends or seasonality, so the insights are only illustrative.
- **Monthly granularity, no gaps.** Growth uses fixed 12- and 3-row offsets, which requires every series to have one row per month.
- **Real manufacturer names** are used only to make the dataset look like the real market. The figures do not represent their actual performance.

Full details are in [`data/assumptions.txt`](data/assumptions.txt).

---

## 🧪 Testing

```bash
python -m pytest
```

| Test | Verifies |
|---|---|
| `test_growth_is_order_independent` | Growth values are correct even if rows arrive shuffled |
| `test_total_growth_respects_selection_and_end_date` | Overall growth uses only the selected series and stops at the end month |
| `test_market_share_sums_to_100` | Shares add up to 100% and are sorted largest first |

---

## 🛠️ Troubleshooting

| Symptom | Fix |
|---|---|
| *"Data could not be loaded"* warning | Run the two commands in [Regenerating the data](#regenerating-the-data-optional). |
| `ValueError: numpy.dtype size changed` | Your global pandas and numpy are mismatched. Use the virtual environment from Quick Start. |
| Growth shows **N/A** | The end month has less than 12 (YoY) or 3 (QoQ) months of history before it. Choose a later end date. |
| KPI values are cut off | The window is too narrow for four cards. Widen the browser or collapse the sidebar. |

---

## 🗺️ Roadmap

- [ ] **Live data:** replace the synthetic dataset with data scraped or fetched from the Vahan Dashboard
- [ ] **Geographic view:** registrations and growth by state on a choropleth map
- [ ] **Forecasting:** a simple seasonal model to project the next quarters
- [ ] **Segment share:** market share within each vehicle category, alongside the overall view
- [ ] **Export:** download the filtered data as CSV
- [ ] **Deployment:** host on Streamlit Community Cloud

---

<div align="center">

Built by [Rohith Adithya S](https://github.com/srohithadithya) as part of an internship assignment.

</div>
