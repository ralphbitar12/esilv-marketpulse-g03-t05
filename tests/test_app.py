import pandas as pd
import pytest

from src.app import dashboard
from src.app.callbacks import select_period


@pytest.fixture
def prices():
    return pd.DataFrame(
        {
            "^IXIC": [100, 102, 110, 115],
            "MSFT": [50, 60, 80, 88],
            "NVDA": [200, 220, 240, 260],
        },
        index=pd.to_datetime(["2026-01-05", "2026-07-01", "2026-11-30", "2026-12-18"]),
    )


def test_select_period(prices):
    assert len(select_period(prices, "1m")) == 2
    assert len(select_period(prices, "6m")) == 3
    assert len(select_period(prices, "1y")) == 4


def test_invalid_period(prices):
    with pytest.raises(ValueError):
        select_period(prices, "invalid")


def test_insufficient_data(prices):
    with pytest.raises(ValueError):
        select_period(prices.iloc[-1:], "1m")


def test_dashboard_callback(monkeypatch, prices):
    monkeypatch.setattr(
        dashboard,
        "fetch_prices",
        lambda: {ticker: prices[ticker] for ticker in prices.columns},
    )
    client = dashboard.create_app().server.test_client()
    assert client.get("/").status_code == 200
    response = client.post(
        "/_dash-update-component",
        json={
            "output": "dashboard-results.children",
            "outputs": {
                "id": "dashboard-results",
                "property": "children",
            },
            "inputs": [
                {
                    "id": "analysis-period",
                    "property": "value",
                    "value": "1m",
                }
            ],
            "changedPropIds": ["analysis-period.value"],
            "state": [],
        },
    )
    assert response.status_code == 200
    content = response.get_data(as_text=True)
    assert "2026-11-30" in content
    assert "+10.00%" in content
    assert "Comparative performance" in content


def test_unavailable_data(monkeypatch):
    def unavailable():
        raise RuntimeError("Test provider unavailable")

    monkeypatch.setattr(dashboard, "fetch_prices", unavailable)
    response = dashboard.create_app().server.test_client().get("/_dash-layout")
    assert response.status_code == 200
    assert "Data unavailable" in response.get_data(as_text=True)
