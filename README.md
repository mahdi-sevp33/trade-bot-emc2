# SLAP Bot

A modular cryptocurrency trading bot for SOL/USDT on LBank, built with `ccxt`.

## Project structure

```
slap_bot/
├── main.py                  # entry point
├── config/
│   └── settings.py          # global configuration
├── data/
│   ├── market_data.py       # LBank connection + OHLCV fetching
│   └── models.py            # Candle / OHLCVSeries data models
├── indicators/
│   ├── ema.py
│   ├── atr.py
│   ├── volume.py
│   └── candle.py
├── strategy/
│   ├── confirmation.py
│   ├── entry.py
│   └── strategy.py
├── risk/
│   ├── position_size.py
│   ├── stop_loss.py
│   └── take_profit.py
├── execution/
│   ├── broker.py
│   └── orders.py
├── backtest/
│   └── engine.py
├── storage/
│   └── signals.py
└── tests/
    ├── test_strategy.py
    └── test_indicators.py
```

## Build phases

The bot is built in 5 phases. Each phase is fully working and testable
before the next one starts.

| Phase | Focus | Status |
|---|---|---|
| 1 | Data layer — fetch 200 candles (1h & 15m) for SOL/USDT from LBank | ✅ Done |
| 2 | Indicators — EMA, ATR, volume, candlestick patterns | ⏳ Next |
| 3 | Strategy & signal generation + storage | ⏳ Planned |
| 4 | Risk management — position sizing, stop-loss, take-profit | ⏳ Planned |
| 5 | Execution & backtesting | ⏳ Planned |

## Setup

```bash
pip install -r requirements.txt
```

## Run (Phase 1)

```bash
python main.py
```

This connects to LBank, fetches 200 closed candles for `SOL/USDT` on the
`1h` and `15m` timeframes, prints a preview, and saves them to
`data_output/sol_usdt_1h.csv` and `data_output/sol_usdt_15m.csv`.

## Test

```bash
pytest tests/ -v
```

`tests/test_market_data.py` covers the Phase 1 data models and fetcher
(including a live-network test that safely skips if LBank isn't reachable).
`tests/test_indicators.py` and `tests/test_strategy.py` are placeholders
that will be filled in during Phases 2 and 3.

## Configuration

All tunable values live in `config/settings.py`: symbol, timeframes,
candle limit, retry/backoff behavior, and placeholders for indicator
periods, risk %, and execution mode — used as each phase is built out.
