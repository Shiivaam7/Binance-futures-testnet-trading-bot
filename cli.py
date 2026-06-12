"""Command-line interface for the Binance Futures Testnet trading bot."""

import argparse
import sys

from bot.exceptions import BinanceAPIError, MissingCredentialsError, TradingBotError, ValidationError
from bot.logging_config import configure_logging, logger
from bot.orders import place_limit_order, place_market_order
from bot.validators import validate_order_params


def build_parser() -> argparse.ArgumentParser:
    """Create and configure the CLI argument parser."""
    parser = argparse.ArgumentParser(
        description="Place Binance Futures Testnet orders from the command line.",
    )
    parser.add_argument("--symbol", required=True, help="Trading pair, for example BTCUSDT")
    parser.add_argument("--side", choices=("BUY", "SELL"), required=True, help="Order side")
    parser.add_argument("--type", choices=("MARKET", "LIMIT"), required=True, help="Order type")
    parser.add_argument("--qty", type=float, required=True, help="Order quantity")
    parser.add_argument("--price", type=float, help="Price for LIMIT orders")
    return parser


def print_order_summary(params: dict) -> None:
    """Display a human-readable order summary."""
    print("\nOrder Request Summary")
    print(f"Symbol: {params['symbol']}")
    print(f"Side: {params['side']}")
    print(f"Order Type: {params['type']}")
    print(f"Quantity: {params['quantity']}")
    if params['type'] == 'LIMIT':
        print(f"Price: {params['price']}")


def print_order_response(response: dict) -> None:
    """Display the order response details."""
    print("\nOrder Response")
    print(f"Order ID: {response.get('order_id', 'N/A')}")
    print(f"Status: {response.get('status', 'N/A')}")
    print(f"Executed Quantity: {response.get('executed_qty', 'N/A')}")
    print(f"Average Price: {response.get('avg_price', 'N/A')}")


def main(argv: list[str] | None = None) -> int:
    """Run the CLI entry point."""
    configure_logging()
    parser = build_parser()
    args = parser.parse_args(argv)

    try:
        params = validate_order_params(
            symbol=args.symbol,
            side=args.side,
            order_type=args.type,
            qty=args.qty,
            price=args.price,
        )

        print_order_summary(params)

        if params["type"] == "MARKET":
            response = place_market_order(params["symbol"], params["side"], params["quantity"])
        else:
            response = place_limit_order(params["symbol"], params["side"], params["quantity"], params["price"])

        print_order_response(response)
        print("\nFinal Result")
        print("SUCCESS")
        return 0
    except (ValidationError, MissingCredentialsError, BinanceAPIError, TradingBotError, ValueError) as exc:
        logger.exception("Trading bot execution failed.")
        print("\nFinal Result")
        print("FAILED")
        print(f"Reason: {exc}")
        return 1
    except Exception as exc:  # noqa: BLE001
        logger.exception("Unexpected runtime failure in CLI.")
        print("\nFinal Result")
        print("FAILED")
        print(f"Reason: Unexpected error: {exc}")
        return 1


if __name__ == "__main__":
    raise SystemExit(main())
