from queue import Queue
from events import EventType

class Backtest:
    def __init__(self, data_handler, strategy, portfolio, execution, events):
        self.events = events
        self.data_handler = data_handler
        self.strategy = strategy
        self.portfolio = portfolio
        self.execution = execution

        self.timestamps = []

    def run(self):
        while self.data_handler.stream_next():
            while not self.events.empty():
                event = self.events.get()
                self.timestamps.append(event.timestamp)
                self._process_event(event)

    def _process_event(self, event):
        if event.type == EventType.MARKET:
            self.execution.update_market_price(event.price)
            self.strategy.onMarket(event)
            self.portfolio.onMarket(event)
            
        elif event.type == EventType.SIGNAL:
            self.portfolio.onSignal(event)

        elif event.type == EventType.ORDER:
            self.execution.onOrder(event)

        elif event.type == EventType.FILL:
            self.portfolio.onFill(event)

        else:
            raise ValueError(f"Unknown event type: {event.type}")
