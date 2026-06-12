"""Order service layer for Binance Futures Testnet."""

from bot.client import FuturesTestnetClient
from bot.exceptions import BinanceAPIError, OrderPlacementError, ValidationError
from bot.logging_config import logger
from bot.validators import validate_order_params


def _normalize_response(raw_response: dict) -> dict:
    """Normalize Binance response fields for easier CLI output."""
    return {
        "order_id": raw_response.get("orderId") or raw_response.get("order_id"),
        "status": raw_response.get("status"),
        "side": raw_response.get("side"),
        "symbol": raw_response.get("symbol"),
        "type": raw_response.get("type"),
        "executed_qty": raw_response.get("executedQty") or raw_response.get("executed_qty"),
        "avg_price": raw_response.get("avgPrice") or raw_response.get("avg_price"),
        "price": raw_response.get("price"),
        "orig_qty": raw_response.get("origQty") or raw_response.get("orig_qty"),
        "client_order_id": raw_response.get("clientOrderId") or raw_response.get("client_order_id"),
    }


def place_market_order(symbol: str, side: str, qty: float) -> dict:
    """Place a market order on Binance Futures Testnet."""
    try:
        params = validate_order_params(symbol=symbol, side=side, order_type="MARKET", qty=qty)
        logger.info("Preparing MARKET order request: %s", params)

        client = FuturesTestnetClient()
        response = client.create_order(
            symbol=params["symbol"],
            side=params["side"],
            order_type=params["type"],
            quantity=params["quantity"],
        )

        normalized = _normalize_response(response)
        logger.info("MARKET order placed successfully: %s", normalized)
        return normalized
    except (ValidationError, BinanceAPIError, ValueError) as exc:
        logger.exception("Failed to place MARKET order.")
        raise OrderPlacementError(str(exc)) from exc


def place_limit_order(symbol: str, side: str, qty: float, price: float) -> dict:
    """Place a limit order on Binance Futures Testnet."""
    try:
        params = validate_order_params(symbol=symbol, side=side, order_type="LIMIT", qty=qty, price=price)
        logger.info("Preparing LIMIT order request: %s", params)

        client = FuturesTestnetClient()
        response = client.create_order(
            symbol=params["symbol"],
            side=params["side"],
            order_type=params["type"],
            quantity=params["quantity"],
            price=params["price"],
        )

        normalized = _normalize_response(response)
        logger.info("LIMIT order placed successfully: %s", normalized)
        return normalized
    except (ValidationError, BinanceAPIError, ValueError) as exc:
        logger.exception("Failed to place LIMIT order.")
        raise OrderPlacementError(str(exc)) from exc
