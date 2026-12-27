import plotly.express as px


def create_trend_chart(df, title, y_col, y_title):
    """
    Creates an interactive line chart showing registration trends over time.
    """
    if df.empty:
        return px.line(title="No data available to display")

    # One point per manufacturer per month (e.g. Mahindra sells both 3W and 4W).
    monthly = df.groupby(['Date', 'Manufacturer'], as_index=False)[y_col].sum()
    fig = px.line(monthly, x='Date', y=y_col, color='Manufacturer',
                  title=title,
                  labels={'Date': 'Date', y_col: y_title},
                  line_shape='spline')
    fig.update_layout(legend_title_text='Manufacturer', hovermode="x unified")
    return fig


def create_market_share_pie_chart(df, date_range):
    """
    Creates a pie chart showing the market share of each manufacturer.
    """
    if df.empty:
        return px.pie(title="No data to display market share")

    title = f"Market Share by Manufacturer ({date_range[0]:%b %Y} to {date_range[1]:%b %Y})"
    fig = px.pie(df, values='Market_Share', names='Manufacturer',
                 title=title,
                 hover_data=['Registrations'],
                 labels={'Market_Share': 'Market Share (%)'})
    fig.update_traces(textposition='inside', textinfo='percent+label')
    return fig


def create_growth_bar_chart(df, title, y_col):
    """
    Creates a bar chart of YoY or QoQ growth for the latest month in df.
    """
    latest_date = df['Date'].max()
    latest = df[df['Date'] == latest_date].dropna(subset=[y_col])
    if latest.empty:
        return px.bar(title="Not enough history to compute growth for the selected period")

    latest = latest.assign(**{y_col: latest[y_col] * 100})
    fig = px.bar(latest, x='Manufacturer', y=y_col, color='Vehicle_Type',
                 title=f"{title} ({latest_date:%b %Y})",
                 labels={y_col: 'Growth (%)', 'Vehicle_Type': 'Vehicle Type'},
                 barmode='group')
    return fig
