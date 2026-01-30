import pandas as pd
import numpy as np

class Performance:
    def __init__(self, equity_curve): # equity curve is how much my entire account is worth at each moment
        self.df = pd.DataFrame(equity_curve, columns=["timestamp", "equity"])
        self.df.set_index("timestamp", inplace=True)

        # volatility: how much your equity fluctuates over time

    def total_return(self): # how much did my money grow overall?
        return self.df["equity"].iloc[-1] / self.df["equity"].iloc[0] - 1

    def sharpe_ratio(self): # how much return did i earn for each unit of volatility i had to endure?
        # sharpe ratio < 0.00 shows that the strategy loses lots of money relative to the risk, while > 2.00 shows that it gains lots of money relative to the risk
        returns = self.df["equity"].pct_change().dropna()
        return np.sqrt(252) * returns.mean() / returns.std()

    def max_drawdown(self): # how much did my portfolio fall from its highest point before recovering?
        # the more negative the value, the worse it is
        roll_max = self.df["equity"].cummax()
        drawdown = self.df["equity"] / roll_max - 1
        return drawdown.min()
