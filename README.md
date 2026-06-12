# Binance Futures Testnet Trading Bot

A production-quality command-line application for placing Binance Futures Testnet orders with environment-based credentials.

## Features

- Futures Testnet only
- BUY and SELL support
- MARKET and LIMIT order support
- Input validation before order submission
- Structured logging to logs/trading.log
- Clear CLI output and exception handling
- Clean architecture with dedicated validation, client, and order service layers

## Setup

1. Ensure Python 3.11+ is installed.
2. Create and activate a virtual environment:
   - python -m venv .venv
   - .\.venv\Scripts\activate
3. Install dependencies:
   - pip install -r requirements.txt
4. Copy .env.example to .env and populate your Binance Futures Testnet credentials.

## Environment Variables

Create a .env file with the following values:

```env
BINANCE_API_KEY=your_testnet_api_key_here
BINANCE_API_SECRET=your_testnet_api_secret_here
```

## Example Commands

Market order:

```bash
python cli.py --symbol BTCUSDT --side BUY --type MARKET --qty 0.001
```

Limit order:

```bash
python cli.py --symbol BTCUSDT --side SELL --type LIMIT --qty 0.001 --price 100000
```

## Assumptions

- The application targets Binance Futures Testnet (USDT-M) only.
- Order symbols are validated as Binance Futures USDT pairs such as BTCUSDT.
- The Binance Testnet API credentials must be available either in your shell environment or in a local .env file.

## Architecture

- cli.py: command-line entry point and user interaction
- bot/validators.py: input validation and normalization
- bot/client.py: Binance Futures Testnet client wrapper
- bot/orders.py: reusable order-placement business logic
- bot/exceptions.py: custom exception hierarchy
- bot/logging_config.py: structured logging setup

## Logging

All request, response, validation, and failure events are written to:

- logs/trading.log

The log format is:

```text
timestamp | level | module | message
```

## Testing

Run the automated tests with:

```bash
python -m unittest discover -s tests
```
