import numpy as np
import pandas as pd

from utils.data_processor import calculate_growth_metrics, calculate_market_share, calculate_total_growth


def make_data():
    dates = pd.date_range('2023-01-01', periods=15, freq='MS')
    rows = [(d, 'A', '2W', 100 + i * 10) for i, d in enumerate(dates)]
    rows += [(d, 'B', '4W', 50) for d in dates]
    return pd.DataFrame(rows, columns=['Date', 'Manufacturer', 'Vehicle_Type', 'Registrations'])


def test_growth_is_order_independent():
    df = calculate_growth_metrics(make_data().sample(frac=1, random_state=0))
    a = df[df['Manufacturer'] == 'A'].set_index('Date')
    assert np.isclose(a.loc['2024-01-01', 'YoY_Growth'], 220 / 100 - 1)
    assert np.isclose(a.loc['2023-04-01', 'QoQ_Growth'], 130 / 100 - 1)
    assert a['YoY_Growth'].isna().sum() == 12


def test_total_growth_respects_selection_and_end_date():
    df = make_data()
    yoy, qoq = calculate_total_growth(df[df['Manufacturer'] == 'A'], pd.Timestamp('2024-01-01'))
    assert np.isclose(yoy, 220 / 100 - 1)
    assert np.isclose(qoq, 220 / 190 - 1)
    assert np.isnan(calculate_total_growth(df, pd.Timestamp('2023-06-01'))[0])


def test_market_share_sums_to_100():
    share = calculate_market_share(make_data())
    assert np.isclose(share['Market_Share'].sum(), 100)
    assert share.iloc[0]['Manufacturer'] == 'A'
