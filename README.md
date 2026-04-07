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
