import numpy as np
import pandas as pd


def calculate_metrics(
    prices: pd.DataFrame,
    benchmark: str = "^IXIC",
) -> dict[str, pd.DataFrame]:
    """Calculate financial performance metrics."""

    if len(prices) < 2:
        raise ValueError("At least two trading dates are required.")

    if prices.shape[1] != 3 or benchmark not in prices.columns:
        raise ValueError("Expected two instruments and one benchmark.")

    if not prices.columns.is_unique:
        raise ValueError("Instrument columns must be unique.")

    if not prices.index.is_unique or not prices.index.is_monotonic_increasing:
        raise ValueError("Trading dates must be unique and sorted.")

    prices = prices.astype(float)

    if not np.isfinite(prices.to_numpy()).all():
        raise ValueError("Price data contains missing or invalid values.")

    if (prices <= 0).any().any():
        raise ValueError("Prices must be positive.")

    daily_returns = prices.pct_change(fill_method=None)

    cumulative_returns = prices / prices.iloc[0] - 1

    base_100 = prices / prices.iloc[0] * 100

    relative_performance = (
        cumulative_returns.drop(columns=benchmark).sub(
            cumulative_returns[benchmark], axis=0
        )
        * 100
    )

    return {
        "daily_returns": daily_returns,
        "cumulative_returns": cumulative_returns,
        "base_100": base_100,
        "relative_performance_pp": relative_performance,
    }
