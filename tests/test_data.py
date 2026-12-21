from pathlib import Path

import pandas as pd

from src.data.normalize import normalize_prices


def test_normalization():
    fixture = Path(__file__).parent / "fixtures" / "prices.csv"
    raw = pd.read_csv(fixture, index_col="Date", parse_dates=True)

    prices = {ticker: raw[ticker] for ticker in raw.columns}
    aligned, missing = normalize_prices(prices)

    assert len(aligned) == 3
    assert aligned.shape[1] == 3
    assert not aligned.isna().any().any()
    assert aligned.index.is_monotonic_increasing
    assert missing["MSFT"] == 1
    assert missing["^IXIC"] == 1
