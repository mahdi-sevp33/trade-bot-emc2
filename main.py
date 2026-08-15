"""
SLAP Bot — entry point.

Phase 1 (current): connects to LBank, fetches 200 candles each for
SOL/USDT on the 1h and 15m timeframes, prints a summary, and saves
them to CSV under data_output/.

Future phases will extend this same entry point to run indicators,
generate strategy signals, apply risk management, and execute trades
(or run a backtest) — without changing how the bot is launched.

Install dependencies first:
    pip install ccxt pandas pytest

Usage:
    python main.py
"""

import os

from config import settings
from data.market_data import MarketDataFetcher


def main():
    print("=== SLAP Bot — Phase 1: Data Layer ===")
    print(f"Symbol: {settings.SYMBOL}")
    print(f"Timeframes: {settings.TIMEFRAMES}")
    print(f"Candle limit: {settings.CANDLE_LIMIT}\n")

    fetcher = MarketDataFetcher()
    series_by_timeframe = fetcher.fetch_multiple()

    os.makedirs(settings.DATA_DIR, exist_ok=True)

    for timeframe, series in series_by_timeframe.items():
        df = series.to_dataframe()

        print(f"--- {timeframe} ({len(df)} closed candles) ---")
        print(df.tail(5).to_string(index=False))

        filename = os.path.join(settings.DATA_DIR, f"sol_usdt_{timeframe}.csv")
        df.to_csv(filename, index=False)
        print(f"Saved to {filename}\n")

    print("Phase 1 complete. Data is ready for Phase 2 (indicators).")


if __name__ == "__main__":
    main()
