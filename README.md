# MarketPulse — G03-T05
## Overview
MarketPulse is a Python application that compares the historical
financial performance of Microsoft and NVIDIA against the NASDAQ
Composite benchmark using an interactive Dash dashboard.
## Team members
| Member | GitHub | Responsibility |
|---|---|---|
| Ralph Bitar | @ralphbitar12 | Data acquisition and project coordination |
| Theo Tavares | @theotavares92600 | Financial analytics, tests and CI |
| Amaury Kemlin | @AKemlin | Dashboard and documentation |
## Financial instruments
| Instrument | Ticker |
|---|---|
| NASDAQ Composite | ^IXIC |
| Microsoft | MSFT |
| NVIDIA | NVDA |
- Data source: Yahoo Finance
- Historical period: One year
- Frequency: Daily
## Features
- Historical financial data acquisition
- Normalization and alignment of financial series
- Daily and cumulative returns
- Base-100 performance comparison
- Performance differences relative to the benchmark
- Interactive period selection
- Automated testing and continuous integration
## Installation on Linux or macOS
Requires Python 3.12 and Git.
```bash
git clone https://github.com/ralphbitar12/esilv-marketpulse-g03-t05.git
cd esilv-marketpulse-g03-t05
python3.12 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
```
## Launch on Linux or macOS
```bash
bash scripts/run.sh
```
## Installation on Windows
```powershell
git clone https://github.com/ralphbitar12/esilv-marketpulse-g03-t05.git
cd esilv-marketpulse-g03-t05
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
```
## Launch on Windows
```powershell
.\.venv\Scripts\python.exe -m src.app.dashboard
```
Open the dashboard at http://127.0.0.1:8050.
## Project structure
    docs/               Project specifications
    src/data/           Financial data acquisition and normalization
    src/analytics/      Financial calculations
    src/app/            Dash dashboard and callbacks
    tests/              Automated tests and offline fixtures
    scripts/            Launch scripts
    .github/workflows/  Continuous integration
## Testing
With the Python environment activated, run:
```bash
ruff check .
ruff format --check .
python -m pytest -q
```
The automated tests use deterministic offline financial data.
## Continuous integration
GitHub Actions automatically executes Ruff quality checks
and automated tests using Python 3.12 on Ubuntu.
## Financial methodology
- Daily return: current price divided by previous price minus one.
- Cumulative return: current price divided by initial price minus one.
- Base 100: current price divided by initial price multiplied by 100.
- Relative performance: difference between the instrument's cumulative
  return and the benchmark's cumulative return, in percentage points.
The three financial series are aligned on common trading dates.
## Limitations
- Live data availability depends on Yahoo Finance.
- Missing or invalid price observations are excluded.
- Stocks use adjusted closing prices, while the NASDAQ Composite
  is a price index.
- Offline testing fixtures contain synthetic prices.
## Project specifications
See [PROJECT_SCOPE.md](docs/PROJECT_SCOPE.md).


## Delivery evidence

See [DELIVERY.md](docs/DELIVERY.md).
