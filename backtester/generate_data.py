import pandas as pd
import numpy as np
from datetime import datetime, timedelta

def generate_dummy_data(
    symbol="AAPL",
    start_price=150.0,
    start_time=datetime(2023, 1, 1, 9, 30),
    periods=10_000,
    freq_seconds=60,
):
    timestamps = [start_time + timedelta(seconds=freq_seconds * i) for i in range(periods)]

    # random walk prices
    returns = np.random.normal(loc=0.0001, scale=0.002, size=periods) # positive drift - price wants to go up
    # generates a slightly upward trending market with noise.
    
    prices = start_price * np.exp(np.cumsum(returns))

    volumes = np.random.randint(100, 5000, size=periods)

    df = pd.DataFrame({
        "timestamp": timestamps,
        "symbol": symbol,
        "price": prices.round(2),
        "volume": volumes
    })

    return df


if __name__ == "__main__":
    df = generate_dummy_data()
    df.to_csv("data.csv", index=False)
    print("Generated data.csv with", len(df), "rows")
