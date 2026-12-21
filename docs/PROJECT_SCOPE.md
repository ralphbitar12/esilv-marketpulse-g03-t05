# MarketPulse — Project Scope

## Team G03-T05

- Ralph Bitar (@ralphbitar12): Project coordination and data acquisition
- Theo Tavares (@theotavares92600): Financial analytics, tests and CI
- Amaury Kemlin (@AKemlin): Dashboard and documentation

Project coordinator: Ralph Bitar

Validation status: Pending instructor approval.

## Financial objective

Compare the historical performance of Microsoft and NVIDIA
against the NASDAQ Composite benchmark.

Target audience: Financial analysts and students.

## Financial instruments

| Instrument | Ticker | Market |
|---|---|---|
| NASDAQ Composite | ^IXIC | NASDAQ |
| Microsoft | MSFT | NASDAQ |
| NVIDIA | NVDA | NASDAQ |

Data source: Yahoo Finance.

## Data requirements

- Historical period: One year
- Frequency: Daily
- Prices: Adjusted or financially comparable closing prices
- Align all three series using common trading dates
- Detect and report missing data
- Use deterministic offline fixtures for automated tests

## Financial indicators

- Daily returns
- Cumulative returns
- Base-100 normalized performance
- Performance differences relative to the benchmark

## Dashboard

- Interactive comparison chart for the three financial series
- Financial performance indicators
- Period or metric selection
- Clear error messages for unavailable data

## Technology

- Python 3.12
- Pandas
- Yahoo Finance via yfinance
- Dash and Plotly
- Pytest
- Ruff
- Git and GitHub Actions

## Collaboration

Every feature must follow the GitHub Issue, branch,
pull request, code review and merge workflow.

Repository:
https://github.com/ralphbitar12/esilv-marketpulse-g03-t05

GitHub backlog:
https://github.com/ralphbitar12/esilv-marketpulse-g03-t05/issues

## Risks and limitations

- External financial data availability
- Missing trading dates
- Differences in price adjustment methodologies
- Dependence on Yahoo Finance availability

## Reproducibility

Installation, launch and test commands will be documented
in the README.
