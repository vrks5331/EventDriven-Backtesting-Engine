# Event-Driven Backtesting Engine

## Overview

This project is a modular, event-driven backtesting engine written in Python. It simulates how trading strategies behave over historical or synthetic market data by processing events one at a time, closely mirroring how real trading systems operate.

The engine is designed to:
- Avoid lookahead bias
- Separate concerns (data, strategy, portfolio, execution)
- Make strategy behavior interpretable
- Demonstrate how strategies interact with different market dynamics

---

## Why Event-Driven?

Many beginner backtests rely on vectorized operations that process entire datasets at once. While efficient, this often introduces lookahead bias, where future information accidentally influences past decisions.

This engine uses an event queue and processes events sequentially:

MarketEvent → SignalEvent → OrderEvent → FillEvent

Each component reacts only to events that have already occurred, just like in live trading systems.

---

## Architecture
```bash
backtester/
│
├── events.py # Event definitions
├── data.py # Market data handler
├── strategy.py # Trading strategy logic
├── portfolio.py # Position & cash management
├── execution.py # Order execution simulation
├── backtest.py # Event loop / orchestrator
├── performance.py # Performance metrics
├── generate_data.py # Synthetic data generator
├── main.py # Entry point
└── data.csv # Generated sample data
```


---

## Event Types

- **MarketEvent** – New market data (price, volume)
- **SignalEvent** – Strategy opinion (LONG / SHORT / FLAT)
- **OrderEvent** – Portfolio instruction (quantity + direction)
- **FillEvent** – Executed trade (price, commission)

This separation allows strategies, execution models, and portfolio logic to be swapped independently.

---

## Strategy Implemented

The current strategy is a simple mean-reversion strategy:

- Buy (LONG) when price falls
- Sell (SHORT) when price rises
- Stay flat otherwise

The strategy is intentionally rule-based and does not rely on machine learning.

---

## Market Data

Market data is synthetically generated using a random walk with a slight upward drift:

- Prices follow a stochastic process
- No short-term autocorrelation
- Realistic noise and volume
- Ideal for testing strategy-market alignment

This allows controlled experimentation without relying on external APIs.

---

## Performance Metrics

The engine computes standard trading performance metrics:

- **Total Return**  
  Overall percentage gain or loss over the backtest period.

- **Sharpe Ratio**  
  Risk-adjusted return, measuring return per unit of volatility.

- **Maximum Drawdown**  
  Largest peak-to-trough loss experienced during the backtest.

These metrics help evaluate both profitability and risk.

---

## Key Insight

When tested on a random walk market with upward drift, the mean-reversion strategy consistently loses money.

This is the expected and correct result.

It demonstrates that:
- Mean-reversion assumptions fail in non–mean-reverting markets
- Short-term price movements alone are not predictive
- The backtesting engine correctly reflects market dynamics rather than producing artificial profits

---

## Future Work
- Add momentum-based strategies
- Parameterized strategies
- Transaction cost models
- Machine learning–based signal generation
- Walk-forward validation

---

## How to Run

### 1. Create and activate a virtual environment

```bash
python -m venv .venv
source .venv/bin/activate   # macOS/Linux
.venv\Scripts\Activate.ps1  # Windows
```

### 2. Install dependencies
```bash
pip install pandas numpy
```

### 3. Generate sample data
```bash
python generate_data.py
```

### 4. Run the backtest
```bash
python main.py
```
