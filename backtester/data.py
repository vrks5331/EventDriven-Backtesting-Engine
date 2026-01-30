import pandas as pd
from events import MarketEvent


class DataHandler:
    def __init__(self, df:pd.DataFrame, events):
        # expected columns: 
        # timestamp, symbol, price, volume
        
        self.df = df.sort_values("timestamp").reset_index(drop=True)
        self.events = events
        self._idx = 0

    def stream_next(self) -> bool:
        # push the next market event into the event queue.
        # returns false when data is exhausted

        if self._idx >= len(self.df):
            return False
        
        row = self.df.iloc[self._idx]
        event = MarketEvent(
            timestamp=row["timestamp"],
            symbol=row["symbol"],
            price=row["price"],
            volume=row["volume"],
        )

        
        self._idx += 1
        self.events.put(event)

        return True


