import plotly.express as px
import plotly.graph_objects as go

TEXT = '#191919'
TEXT_MUTED = '#666666'
GRID = '#ececec'
NEUTRAL = '#9c9c9c'
# Validated 8-hue categorical palette, assigned in fixed order.
PALETTE = ['#257de0', '#f47230', '#00b894', '#f2a600', '#ee7fac', '#008a17', '#6a4ce2', '#ec4647']
VEHICLE_COLORS = {'2W': PALETTE[0], '3W': PALETTE[1], '4W': PALETTE[2]}


def manufacturer_colors(df):
    """
    Fixed color per manufacturer (by overall volume), so filtering never repaints a line.
    shortcut: manufacturers beyond the 8 palette hues share a neutral gray; fold into "Other" if more are added.
    """
    ranked = df.groupby('Manufacturer')['Registrations'].sum().sort_values(ascending=False).index
    return {m: PALETTE[i] if i < len(PALETTE) else NEUTRAL for i, m in enumerate(ranked)}


def style_figure(fig, title):
    """Shared light styling for every chart."""
    fig.update_layout(
        template='plotly_white',
        title=dict(text=title, x=0, xanchor='left', font=dict(size=16, color=TEXT)),
        font=dict(family='"Source Sans Pro", "Source Sans 3", sans-serif', size=13, color=TEXT_MUTED),
        paper_bgcolor='rgba(0,0,0,0)',
        plot_bgcolor='rgba(0,0,0,0)',
        margin=dict(l=8, r=8, t=56, b=8),
        legend=dict(orientation='h', yanchor='bottom', y=1.0, xanchor='left', x=0, title_text=''),
        hoverlabel=dict(bgcolor='white', bordercolor=GRID, font=dict(color=TEXT)),
        bargap=0.3,
        barcornerradius=4,
    )
    fig.update_xaxes(showgrid=False, linecolor=GRID, title_text='')
    fig.update_yaxes(gridcolor=GRID, zerolinecolor='#cccccc', title_font=dict(size=12))
    return fig


def empty_figure(message):
    fig = go.Figure()
    fig.add_annotation(text=message, showarrow=False, font=dict(size=14, color=TEXT_MUTED))
    fig.update_xaxes(visible=False)
    fig.update_yaxes(visible=False)
    return style_figure(fig, '')


def create_trend_chart(df, color_map, group_by='Manufacturer'):
    """Monthly registrations, one line per manufacturer or vehicle type."""
    if df.empty:
        return empty_figure("No data available to display")

    # One point per group per month (e.g. Mahindra sells both 3W and 4W).
    monthly = df.groupby(['Date', group_by], as_index=False)['Registrations'].sum()
    fig = px.line(monthly, x='Date', y='Registrations', color=group_by,
                  color_discrete_map=color_map,
                  labels={'Registrations': 'Registrations', 'Vehicle_Type': 'Vehicle Type'})
    fig.update_traces(line=dict(width=2), hovertemplate='%{y:,.0f}')
    fig.update_layout(hovermode='x unified')
    fig.update_xaxes(hoverformat='%b %Y')
    return style_figure(fig, f"Monthly registrations by {group_by.replace('_', ' ').lower()}")


def create_market_share_chart(df, color_map, date_range):
    """Horizontal bars of each manufacturer's share, largest first."""
    if df.empty:
        return empty_figure("No data to display market share")

    fig = px.bar(df, x='Market_Share', y='Manufacturer', orientation='h',
                 color='Manufacturer', color_discrete_map=color_map,
                 text=df['Market_Share'].map('{:.1f}%'.format),
                 custom_data=['Registrations'])
    fig.update_traces(textposition='outside', textfont=dict(color=TEXT), cliponaxis=False,
                      hovertemplate='<b>%{y}</b><br>Share: %{x:.1f}%<br>Registrations: %{customdata[0]:,}<extra></extra>')
    fig.update_layout(showlegend=False, height=max(260, 44 * len(df)))
    fig.update_yaxes(categoryorder='total ascending', title_text='', gridcolor='rgba(0,0,0,0)')
    fig.update_xaxes(title_text='Market share (%)', showticklabels=False)
    return style_figure(fig, f"Market share, {date_range[0]:%b %Y} – {date_range[1]:%b %Y}")


def create_growth_bar_chart(df, title, y_col):
    """Growth (%) per manufacturer and vehicle type for the latest month in df."""
    latest_date = df['Date'].max()
    latest = df[df['Date'] == latest_date].dropna(subset=[y_col])
    if latest.empty:
        return empty_figure("Not enough history to compute growth for this period")

    # One full-width bar per manufacturer + type (grouped mode leaves gaps for absent types).
    latest = latest.sort_values(['Vehicle_Type', y_col], ascending=[True, False]).assign(
        **{y_col: latest[y_col] * 100, 'Label': latest['Manufacturer'] + ' · ' + latest['Vehicle_Type']})
    fig = px.bar(latest, x=y_col, y='Label', orientation='h', color='Vehicle_Type',
                 color_discrete_map=VEHICLE_COLORS,
                 labels={y_col: 'Growth (%)', 'Vehicle_Type': 'Vehicle Type'},
                 category_orders={'Vehicle_Type': list(VEHICLE_COLORS)})
    fig.update_traces(hovertemplate='<b>%{y}</b><br>%{x:+.1f}%<extra></extra>')
    fig.update_layout(height=max(300, 34 * len(latest) + 90))
    # Plotly draws categories bottom-up, so reverse to list the first row at the top.
    fig.update_yaxes(categoryorder='array', categoryarray=latest['Label'].tolist()[::-1],
                     title_text='', gridcolor='rgba(0,0,0,0)')
    style_figure(fig, f"{title} · {latest_date:%b %Y}")
    fig.update_xaxes(ticksuffix='%', showgrid=True, gridcolor=GRID, zeroline=True,
                     zerolinecolor='#cccccc', zerolinewidth=1.5, title_text='Growth (%)')
    return fig
