from dash import Dash, dcc, html

from src.app.callbacks import period_content, register_callbacks
from src.data.fetch import fetch_prices
from src.data.normalize import normalize_prices


def create_app() -> Dash:
    app = Dash(__name__)
    app.title = "MarketPulse"
    prices = None
    missing = {}
    load_error = None
    try:
        prices, missing = normalize_prices(fetch_prices())
    except (RuntimeError, ValueError) as error:
        load_error = str(error)
    app.layout = html.Main(
        [
            html.H1("MarketPulse"),
            html.P("NASDAQ Composite, Microsoft and NVIDIA"),
            html.Label("Analysis period"),
            dcc.Dropdown(
                id="analysis-period",
                options=[
                    {"label": "1 month", "value": "1m"},
                    {"label": "3 months", "value": "3m"},
                    {"label": "6 months", "value": "6m"},
                    {"label": "1 year", "value": "1y"},
                ],
                value="1y",
                clearable=False,
                disabled=prices is None,
            ),
            html.Div(
                period_content(prices, missing, "1y", load_error),
                id="dashboard-results",
            ),
        ],
        style={
            "maxWidth": "1200px",
            "margin": "auto",
            "padding": "24px",
            "fontFamily": "Arial, sans-serif",
        },
    )
    register_callbacks(app, prices, missing, load_error)
    return app


if __name__ == "__main__":
    create_app().run(debug=False)
