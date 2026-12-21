import pandas as pd
import pytest

from src.analytics.metrics import calculate_metrics


@pytest.fixture
def prices():
    return pd.DataFrame(
        {
            "^IXIC": [100, 102, 105],
            "MSFT": [50, 55, 60],
            "NVDA": [200, 190, 220],
        },
        index=pd.date_range("2026-01-05", periods=3),
    )


def test_daily_returns(prices):
    results = calculate_metrics(prices)

    assert results["daily_returns"]["MSFT"].iloc[1] == pytest.approx(0.10)
    assert results["daily_returns"]["NVDA"].iloc[1] == pytest.approx(-0.05)
    assert results["daily_returns"].iloc[0].isna().all()


def test_cumulative_returns(prices):
    results = calculate_metrics(prices)

    assert results["cumulative_returns"]["MSFT"].iloc[-1] == pytest.approx(0.20)
    assert results["cumulative_returns"]["NVDA"].iloc[-1] == pytest.approx(0.10)


def test_base_100(prices):
    results = calculate_metrics(prices)

    assert (results["base_100"].iloc[0] == 100).all()
    assert results["base_100"]["MSFT"].iloc[-1] == pytest.approx(120)


def test_relative_performance(prices):
    results = calculate_metrics(prices)

    assert results["relative_performance_pp"]["MSFT"].iloc[-1] == pytest.approx(15)
    assert results["relative_performance_pp"]["NVDA"].iloc[-1] == pytest.approx(5)


def test_empty_data(prices):
    with pytest.raises(ValueError):
        calculate_metrics(prices.iloc[0:0])


def test_missing_data(prices):
    prices.loc[prices.index[0], "MSFT"] = float("nan")

    with pytest.raises(ValueError):
        calculate_metrics(prices)


def test_invalid_prices(prices):
    prices.loc[prices.index[0], "NVDA"] = 0

    with pytest.raises(ValueError):
        calculate_metrics(prices)
