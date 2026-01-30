from dataclasses import dataclass, field
from abc import ABC
from enum import Enum
from datetime import datetime


class EventType(Enum):
    MARKET = "MARKET"
    SIGNAL = "SIGNAL"
    ORDER = "ORDER"
    FILL = "FILL"

class Direction(Enum):
    LONG = 1
    SHORT = -1
    FLAT = 0


@dataclass
class Event(ABC):
    timestamp: datetime  # every single class that extends Event has these two properties 
    type: EventType = field(init=False)


@dataclass
class MarketEvent(Event): # PRICE - this is what the market did. 
    symbol: str
    price: float
    volume: float # how much is traded during that period

    def __post_init__(self):
        self.type = EventType.MARKET  # sets the type of the MarketEvent after the object has been initialized with symbol, price, and volume


@dataclass
class SignalEvent(Event): # OPINION - given what i've seen so far, this is what i believe. 
    symbol: str
    direction: int  # what the strategy wants to do. +1 (go long/buy/increase exposure), -1 (go short/sell/decrease exposure), 0 (exit/neutral)
    # for example: "i think price will go up" if +1, "i think price will go down" if -1

    def __post_init__(self):
        self.type = EventType.SIGNAL


@dataclass
class OrderEvent(Event): # INSTRUCTION - given that belief and my constraints, do this. 
    symbol: str
    quantity: int # how many units of assets (stocks, futures, etc) to trade? 
    direction: int # +1 buy, -1 sell
    # for example: "buy 100 shares" if +1, "sell 100 shares" if -1

    def __post_init__(self):
        self.type = EventType.ORDER


@dataclass
class FillEvent(Event): # REALITY - here's what actually happened. 
    symbol: str
    quantity: int
    fill_price: float # the actual executed price
    commission: float = 0.0 # external fees like broker fees and transaction costs

    def __post_init__(self):
        self.type = EventType.FILL
