# 50-Day Moving Average Sector Rotation Strategy with Volatility Normalization

Backtests a 50-day MA trend-following strategy across 11 S&P sector ETFs with Rob Carver-style volatility normalization. Benchmarked against SPY.

## Setup

1. Install dependencies:
```
pip install -r requirements.txt
```

2. Set your Polygon.io API key:

Windows (PowerShell):
```
$env:POLYGON_API_KEY = "your_key_here"
```

Mac/Linux:
```
export POLYGON_API_KEY="your_key_here"
```

3. Run the script:
```
python pltr_ma_backtest.py
```

## Configuration

Edit the variables at the top of the script to customize:

- `ticker_list` — which ETFs to trade
- `start_date` / `end_date` — backtest date range
- `moving_average_window` — MA lookback period (default 50)
- `vol_target` — annualized volatility target (default 0.15)
- `transaction_cost` — cost per trade as a decimal (default 0.001)

## Output

- Prints total return, Sharpe ratio, and max drawdown
- Saves a 3-panel chart (`MAtest.png`) showing equity curve vs SPY, drawdowns, and rolling Sharpe ratio

## Background

This project started as a simple 50-day moving average backtest on a single stock (PLTR) using daily data from the Polygon API. The original strategy went long when price was above the 50-day MA and flat when below, with a one-day signal lag to avoid look-ahead bias and a 0.1% transaction cost applied on each entry and exit.

The initial single-stock results showed the strategy significantly underperformed buy-and-hold, with steep drawdowns around 40%. To reduce single-stock risk, the strategy was expanded to run across 30 individual stocks diversified across sectors. This improved the equity curve smoothness and brought drawdowns down to roughly 4%, but the strategy still lagged SPY.

A friend suggested volatility normalizing the returns, pointing out that each sector ETF and the benchmark carry different volatilities, which biases equal-weight allocation toward higher-vol names. Taking inspiration from Rob Carver's systematic trading framework, the strategy was refactored to use a 35-day exponentially weighted volatility estimate per instrument, with a vol floor to prevent unstable position sizing, and a 15% annualized volatility target to rescale normalized returns back to realistic magnitudes.

The stock universe was also swapped from 30 individual names to 11 S&P sector ETFs (XLK, XLF, XLV, XLY, XLI, XLE, XLC, XLP, XLU, XLB, XLRE) to reduce idiosyncratic risk and potential overfitting to individual stock behavior. The final output compares the equal-weighted vol-normalized sector rotation strategy against SPY, with a three-panel chart showing the equity curve, drawdowns, and rolling Sharpe ratio.
