from events import SignalEvent, Direction

class Strategy:
    def __init__(self, events):
        self.events = events
        self.prev_price = None
        self.position = Direction.FLAT # what the system thinks should be done - buy, sell, or do nothing?

    def onMarket(self, event):
        # First tick: just initialize memory
        if self.prev_price is None:
            self.prev_price = event.price
            return

        # Price change
        if event.price < self.prev_price and self.position != Direction.LONG:
            direction = Direction.LONG

        elif event.price > self.prev_price and self.position != Direction.SHORT:
            direction = Direction.SHORT

        # mean reversion strategy - the price of the asset will trend back towards its historical average
        # the market i generated in generate_data.py is slightly upward trending, but this fights against that by selling when the price is trending upwards
        # by doing that, it accumulates losses because it sells when the price is trending upward, when it should actually be buying. 
        

        else:
            return  # no signal

        signal = SignalEvent(
            timestamp=event.timestamp,
            symbol=event.symbol,
            direction=direction.value
        )

        self.events.put(signal)
        self.position = direction
        self.prev_price = event.price
        print(event)

