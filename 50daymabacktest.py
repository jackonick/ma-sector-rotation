import pandas as pd
import numpy as np
from polygon import RESTClient
import matplotlib.pyplot as plt
import os as o

#50 day moving average sector rotation strategy with volatility normalization

clientapi = o.environ.get("POLYGON_API_KEY")
client = RESTClient(api_key=clientapi)

ticker_list = ["XLK", "XLF", "XLV", "XLY", "XLI", "XLE", "XLC", "XLP", "XLU", "XLB", "XLRE"]
start_date = "2023-01-01"
end_date = "2026-04-06"
moving_average_window = 50
vol_target = 0.15
transaction_cost = .001

def backtest (ticker):
    aggs = []
    for a in client.list_aggs(
        ticker = ticker,
        multiplier=1,
        timespan="day",
        from_=start_date,
        to=end_date,
        limit=50000
    ):
        aggs.append(a)

    df = pd.DataFrame([{
        "timestamp": a.timestamp,
        "open": a.open,
        "high": a.high,
        "low": a.low,
        "close": a.close,
        "volume": a.volume
    } for a in aggs])

    df["timestamp"] = pd.to_datetime(df["timestamp"], unit="ms")
    df = df.set_index("timestamp")

    close = df["close"]
    ma50 = close.rolling(window=moving_average_window).mean()
    signal = (close > ma50).astype(int)
    signal = signal.shift(1)
    daily_returns = close.pct_change()
    strategy_returns = daily_returns * signal
    strategy_returns = strategy_returns - transaction_cost * (signal.diff() != 0) 
    vol = daily_returns.ewm(span=35).std()
    vol = vol.clip(lower=0.005)
    normalized_returns = strategy_returns / vol
    normalized_returns *= vol_target / np.sqrt(256)
    
    return normalized_returns

def benchmark (ticker):
    aggs = []
    for a in client.list_aggs(
        ticker = ticker,
        multiplier=1,
        timespan="day",
        from_=start_date,
        to=end_date,
        limit=50000
    ):
        aggs.append(a)

    df = pd.DataFrame([{
        "timestamp": a.timestamp,
        "open": a.open,
        "high": a.high,
        "low": a.low,
        "close": a.close,
        "volume": a.volume
    } for a in aggs])

    df["timestamp"] = pd.to_datetime(df["timestamp"], unit="ms")
    df = df.set_index("timestamp")
    
    close = df["close"]
    daily_returns = close.pct_change()
    cumulative_returns = (1 + daily_returns).cumprod()
    
    return cumulative_returns

strat_dict = {}

for ticker in ticker_list:
    strat_dict[ticker] = backtest(ticker)

all_returns = pd.DataFrame(strat_dict)
strategy_returns = all_returns.mean(axis=1)
    
#calculators
cumulative_returns = (1 + strategy_returns).cumprod()
total_return = (cumulative_returns.iloc[-1] - 1) * 100
sharpe = (strategy_returns.mean() / strategy_returns.std()) * np.sqrt(252)
running_max = cumulative_returns.cummax()
drawdown = (cumulative_returns - running_max) / running_max
max_drawdown = drawdown.min() * 100
rolling_sharpe = (strategy_returns.rolling(window=moving_average_window).mean() / strategy_returns.rolling(window=moving_average_window).std()) * np.sqrt(252)

sp = benchmark("SPY")

#matplot
fig, axes = plt.subplots(3)
axes[0].plot(cumulative_returns, label="cumulative_returns")
axes[0].plot(sp, label="SPY returns")
axes[1].plot(drawdown, label="drawdown")
axes[2].plot(rolling_sharpe, label="rolling_sharpe")

axes[0].set_title("strategy returns")
axes[1].set_title("drawdown")
axes[2].set_title("rolling sharpe ratio")

axes[0].legend()
axes[1].legend()
axes[2].legend()

fig.tight_layout()
plt.savefig("MAtest.png")

print(f"cumulative returns: {cumulative_returns.iloc[-1]:.2f} total returns: {total_return:.2f} sharpe ratio: {sharpe:.2f} max drawdown: {max_drawdown:.2f}")