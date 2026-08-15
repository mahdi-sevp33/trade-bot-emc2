"""
Core data models shared across the bot.

Keeping these as plain dataclasses (rather than passing raw lists/dicts
around) gives every later phase — indicators, strategy, risk, execution —
a single, typed, well-understood shape of what a "candle" is.
"""

from dataclasses import dataclass
from datetime import datetime
from typing import List

import pandas as pd


@dataclass
class Candle:
    """A single OHLCV candle."""
    timestamp: int       # raw exchange timestamp, milliseconds since epoch
    datetime: datetime   # human-readable UTC datetime
    open: float
    high: float
    low: float
    close: float
    volume: float


@dataclass
class OHLCVSeries:
    """A sequence of candles for one symbol + timeframe."""
    symbol: str
    timeframe: str
    candles: List[Candle]

    def __len__(self) -> int:
        return len(self.candles)

    def to_dataframe(self) -> pd.DataFrame:
        """Convert to a pandas DataFrame for analysis/CSV export."""
        return pd.DataFrame(
            [
                {
                    "datetime": c.datetime,
                    "open": c.open,
                    "high": c.high,
                    "low": c.low,
                    "close": c.close,
                    "volume": c.volume,
                }
                for c in self.candles
            ]
        )

    def latest(self) -> Candle:
        """Return the most recent candle."""
        if not self.candles:
            raise ValueError("OHLCVSeries has no candles")
        return self.candles[-1]
