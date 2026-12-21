import numpy as np
import pandas as pd


def normalize_prices(
    prices: dict[str, pd.Series],
) -> tuple[pd.DataFrame, dict[str, int]]:
    """Clean three financial series and align common trading dates."""
    if len(prices) != 3:
        raise ValueError("Exactly three financial series are required")

    cleaned = {}

    for ticker, series in prices.items():
        series = pd.to_numeric(series, errors="coerce").sort_index()
        series.index = pd.DatetimeIndex(series.index).tz_localize(None).normalize()

        series = series[~series.index.duplicated(keep="last")]
        series = series.replace([np.inf, -np.inf], np.nan)
        series = series.where(series > 0)

        cleaned[ticker] = series

    combined = pd.concat(cleaned, axis=1).sort_index()

    missing = combined.isna().sum().to_dict()
    aligned = combined.dropna()

    if len(aligned) < 2:
        raise ValueError("Insufficient common trading dates")

    aligned.index.name = "Date"

    return aligned, missing
