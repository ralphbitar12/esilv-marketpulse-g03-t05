import pandas as pd
import yfinance as yf

TICKERS = ("^IXIC", "MSFT", "NVDA")


def fetch_prices(
    tickers: tuple[str, ...] = TICKERS,
    period: str = "1y",
) -> dict[str, pd.Series]:
    """Download historical daily closing prices."""
    prices = {}

    for ticker in tickers:
        try:
            history = yf.Ticker(ticker).history(
                period=period,
                interval="1d",
                auto_adjust=True,
                actions=False,
            )
        except Exception as error:
            raise RuntimeError(f"Unable to retrieve data for {ticker}") from error

        if history.empty or "Close" not in history:
            raise ValueError(f"No historical prices available for {ticker}")

        prices[ticker] = history["Close"].rename(ticker)

    return prices
