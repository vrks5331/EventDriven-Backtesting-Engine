from events import OrderEvent

class Portfolio:
    def __init__(self, events, initial_cash=100_000):
        self.events = events
        self.cash = initial_cash # uninvested money
        self.position = 0 # net shares owned
        self.last_price = None # most recent market price
        self.equity_curve = [] # account value over time

    def onSignal(self, event):
        quantity = 100
        order = OrderEvent(
            timestamp=event.timestamp,
            symbol=event.symbol,
            quantity=quantity,
            direction=event.direction
        )
        self.events.put(order)
        print(event)


    def onFill(self, event):
        self.position += event.quantity
        self.cash -= event.quantity * event.fill_price + event.commission # subtracts from total cash the cost of all assets and the commission
        self.update_equity(event.timestamp)
        print(event)


    def onMarket(self, event):
        self.last_price = event.price
        self.update_equity(event.timestamp)
        print(event)


    def update_equity(self, timestamp):
        if self.last_price is None:
            return
        equity = self.cash + self.position * self.last_price # ownership of all assets, including cash and number of actual units of asset multiplied by their value based on the last price
        self.equity_curve.append((timestamp, equity))
