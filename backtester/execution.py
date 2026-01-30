from events import FillEvent

class ExecutionHandler:
    def __init__(self, events):
        self.events = events
        self.last_price = None

    def update_market_price(self, price):
        self.last_price = price

    def onOrder(self, event):
        fill = FillEvent(
            timestamp=event.timestamp,
            symbol=event.symbol,
            quantity=event.quantity * event.direction, # monitors the direction of the trade
            fill_price=self.last_price,
            commission=1.0
        )
        self.events.put(fill)
        print(event)

