from dash import Dash, html

from src.app.layout import render_results
from src.data.fetch import fetch_prices
from src.data.normalize import normalize_prices


def create_app() -> Dash:
    app = Dash(__name__)
    app.title = "MarketPulse"

    try:
        prices, missing = normalize_prices(fetch_prices())
        content = render_results(prices, missing)

    except (RuntimeError, ValueError) as error:
        content = [
            html.P(
                f"Data unavailable: {error}",
                style={"color": "#b91c1c"},
            )
        ]

    app.layout = html.Main(
        [
            html.H1("MarketPulse"),
            html.P("NASDAQ Composite, Microsoft and NVIDIA"),
            html.Div(content, id="dashboard-results"),
        ],
        style={
            "maxWidth": "1200px",
            "margin": "auto",
            "padding": "24px",
            "fontFamily": "Arial, sans-serif",
        },
    )

    return app


if __name__ == "__main__":
    create_app().run(debug=False)