"""Validation helpers for CLI input and order parameters."""

import re

from bot.exceptions import ValidationError


_SYMBOL_PATTERN = re.compile(r"^[A-Z0-9]{2,12}USDT$", re.IGNORECASE)


def validate_symbol(symbol: str) -> str:
    """Validate and normalize the futures symbol."""
    if not isinstance(symbol, str) or not symbol.strip():
        raise ValidationError("Symbol is required.")

    normalized = symbol.strip().upper()
    if not _SYMBOL_PATTERN.fullmatch(normalized):
        raise ValidationError(
            "Invalid symbol format. Use a Binance Futures USDT pair such as BTCUSDT."
        )

    return normalized


def validate_side(side: str) -> str:
    """Validate the order side."""
    if not isinstance(side, str) or not side.strip():
        raise ValidationError("Side is required.")

    normalized = side.strip().upper()
    if normalized not in {"BUY", "SELL"}:
        raise ValidationError("Side must be BUY or SELL.")

    return normalized


def validate_order_type(order_type: str) -> str:
    """Validate the order type."""
    if not isinstance(order_type, str) or not order_type.strip():
        raise ValidationError("Order type is required.")

    normalized = order_type.strip().upper()
    if normalized not in {"MARKET", "LIMIT"}:
        raise ValidationError("Order type must be MARKET or LIMIT.")

    return normalized


def validate_quantity(quantity: float) -> float:
    """Validate the quantity value."""
    try:
        value = float(quantity)
    except (TypeError, ValueError) as exc:
        raise ValidationError("Quantity must be a valid number.") from exc

    if value <= 0:
        raise ValidationError("Quantity must be greater than zero.")

    return value


def validate_price(price: float | None, order_type: str) -> float | None:
    """Validate the order price for LIMIT orders."""
    if order_type == "MARKET":
        return None

    if price is None:
        raise ValidationError("Price is required for LIMIT orders.")

    try:
        value = float(price)
    except (TypeError, ValueError) as exc:
        raise ValidationError("Price must be a valid number.") from exc

    if value <= 0:
        raise ValidationError("Price must be greater than zero for LIMIT orders.")

    return value


def validate_order_params(symbol: str, side: str, order_type: str, qty: float, price: float | None = None) -> dict:
    """Validate user input and return normalized order parameters."""
    normalized_symbol = validate_symbol(symbol)
    normalized_side = validate_side(side)
    normalized_type = validate_order_type(order_type)
    normalized_qty = validate_quantity(qty)
    normalized_price = validate_price(price, normalized_type)

    return {
        "symbol": normalized_symbol,
        "side": normalized_side,
        "type": normalized_type,
        "quantity": normalized_qty,
        "price": normalized_price,
    }
