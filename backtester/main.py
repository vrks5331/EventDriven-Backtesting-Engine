from strategy import Strategy
from portfolio import Portfolio
from execution import ExecutionHandler
from backtest import Backtest
from data import DataHandler
from queue import Queue
from performance import Performance
import pandas as pd


def main():
    events = Queue()

    df = pd.read_csv('data.csv')  # Load your data file here
    data = DataHandler(df, events)
    strategy = Strategy(events)
    portfolio = Portfolio(events)
    execution = ExecutionHandler(events)

    bt = Backtest(
        data_handler=data,
        strategy=strategy,
        portfolio=portfolio,
        execution=execution,
        events=events
    )

    bt.run()

    
    perf = Performance(portfolio.equity_curve)

    print("Total Return:", perf.total_return())
    print("Sharpe Ratio:", perf.sharpe_ratio())
    print("Max Drawdown:", perf.max_drawdown())



if __name__ == "__main__":
    main()
