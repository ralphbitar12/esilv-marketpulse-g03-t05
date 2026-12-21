import pandas as pd
import plotly.graph_objects as go
from dash import dcc, html

from src.analytics.metrics import calculate_metrics

NAMES = {
    "^IXIC": "NASDAQ Composite",
    "MSFT": "Microsoft",
    "NVDA": "NVIDIA",
}


def kpi_card(title: str, value: str):
    return html.Div(
        [html.Div(title), html.H2(value)],
        style={
            "padding": "16px",
            "backgroundColor": "#f1f5f9",
            "borderRadius": "8px",
        },
    )


def render_results(prices: pd.DataFrame, missing: dict[str, int]):
    metrics = calculate_metrics(prices)

    cumulative = metrics["cumulative_returns"].iloc[-1]
    relative = metrics["relative_performance_pp"].iloc[-1]
    base_100 = metrics["base_100"]

    cards = [
        kpi_card(NAMES[ticker], f"{cumulative[ticker]:+.2%}")
        for ticker in NAMES
    ]

    cards += [
        kpi_card(
            f"{NAMES[ticker]} vs benchmark",
            f"{relative[ticker]:+.2f} pp",
        )
        for ticker in ("MSFT", "NVDA")
    ]

    figure = go.Figure()

    for ticker, name in NAMES.items():
        figure.add_scatter(
            x=base_100.index,
            y=base_100[ticker],
            mode="lines",
            name=name,
        )

    figure.update_layout(
        title="Comparative performance",
        template="plotly_white",
        xaxis_title="Date",
        yaxis_title="Base 100",
        legend={"orientation": "h"},
    )

    return [
        html.P(
            f"Period: {prices.index[0]:%Y-%m-%d} "
            f"to {prices.index[-1]:%Y-%m-%d} | Daily data"
        ),
        html.Div(
            cards,
            style={
                "display": "grid",
                "gridTemplateColumns": "repeat(auto-fit, minmax(170px, 1fr))",
                "gap": "12px",
            },
        ),
        dcc.Graph(figure=figure),
        html.P(
            f"Missing observations excluded: {sum(missing.values())}"
        ),
        html.P(
            "Source: Yahoo Finance. Stocks use adjusted closing prices. "
            "Relative performance is measured in percentage points."
        ),
    ]