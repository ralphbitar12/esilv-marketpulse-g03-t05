import pandas as pd
from dash import Input, Output, html

from src.app.layout import render_results

PERIOD_MONTHS = {"1m": 1, "3m": 3, "6m": 6, "1y": 12}


def select_period(prices: pd.DataFrame, period: str) -> pd.DataFrame:
    if period not in PERIOD_MONTHS:
        raise ValueError("Invalid analysis period.")
    if prices.empty:
        raise ValueError("No data available.")
    end = prices.index[-1]
    start = end - pd.DateOffset(months=PERIOD_MONTHS[period])
    selected = prices.loc[prices.index >= start]
    if len(selected) < 2:
        raise ValueError("Insufficient data for the selected period.")
    return selected


def period_content(prices, missing, period, load_error=None):
    if prices is None:
        return [
            html.P(
                f"Data unavailable: {load_error}",
                style={"color": "#b91c1c"},
            )
        ]
    try:
        return render_results(select_period(prices, period), missing)
    except ValueError as error:
        return [html.P(str(error), style={"color": "#b91c1c"})]


def register_callbacks(app, prices, missing, load_error):
    @app.callback(
        Output("dashboard-results", "children"),
        Input("analysis-period", "value"),
    )
    def update_dashboard(period):
        return period_content(prices, missing, period, load_error)
