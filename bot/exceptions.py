"""Custom exceptions for the Binance Futures Testnet trading bot."""


class TradingBotError(Exception):
    """Base exception for the trading bot."""


class ValidationError(TradingBotError):
    """Raised when a user-provided value is invalid."""


class MissingCredentialsError(TradingBotError):
    """Raised when Binance API credentials are not available."""


class BinanceAPIError(TradingBotError):
    """Raised when Binance rejects the request or the API call fails."""


class NetworkError(TradingBotError):
    """Raised when the network or the Binance service is unavailable."""


class OrderPlacementError(TradingBotError):
    """Raised when an order cannot be created or confirmed."""
