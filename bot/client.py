"""Binance Futures Testnet client wrapper using the REST API."""

import hashlib
import hmac
import os
import time
from pathlib import Path
from urllib.parse import urlencode

import requests
from dotenv import load_dotenv

from bot.exceptions import BinanceAPIError, MissingCredentialsError, NetworkError
from bot.logging_config import logger


class FuturesTestnetClient:
    """Direct wrapper around the Binance Futures Testnet REST API."""

    BASE_URL = "https://testnet.binancefuture.com/fapi/v1"

    def __init__(self) -> None:
        env_path = Path(__file__).resolve().parents[1] / ".env"
        load_dotenv(env_path)

        self.api_key = os.getenv("BINANCE_API_KEY", "").strip()
        self.api_secret = os.getenv("BINANCE_API_SECRET", "").strip()

        if not self.api_key or not self.api_secret:
            logger.error("Missing Binance API credentials in environment variables.")
            raise MissingCredentialsError(
                "Missing API credentials. Set BINANCE_API_KEY and BINANCE_API_SECRET in your environment or .env file."
            )

        self.session = requests.Session()
        logger.info("Binance Futures Testnet REST client initialized successfully.")

    def _sign(self, params: dict) -> str:
        query_string = urlencode(params)
        return hmac.new(self.api_secret.encode("utf-8"), query_string.encode("utf-8"), hashlib.sha256).hexdigest()

    def _request(self, method: str, path: str, params: dict | None = None) -> dict:
        try:
            payload = dict(params or {})
            payload["timestamp"] = int(time.time() * 1000)
            payload["signature"] = self._sign(payload)

            response = self.session.request(
                method=method,
                url=f"{self.BASE_URL}{path}",
                params=payload,
                headers={"X-MBX-APIKEY": self.api_key},
                timeout=30,
            )

            try:
                json_response = response.json()
            except ValueError as exc:
                raise BinanceAPIError("Binance returned an invalid JSON response.") from exc

            if response.status_code >= 400:
                error_message = json_response.get("msg", json_response)
                raise BinanceAPIError(f"Binance API error: {error_message}")

            logger.info("Binance Futures Testnet response: %s", json_response)
            return json_response
        except requests.RequestException as exc:
            logger.exception("Network failure while calling Binance Futures Testnet.")
            raise NetworkError(f"Network failure while calling Binance Futures Testnet: {exc}") from exc
        except BinanceAPIError:
            raise
        except Exception as exc:  # noqa: BLE001
            logger.exception("Unexpected failure while calling Binance Futures Testnet.")
            raise BinanceAPIError(f"Unexpected Binance API failure: {exc}") from exc

    def create_order(self, *, symbol: str, side: str, order_type: str, quantity: float, price: float | None = None) -> dict:
        """Create a futures order and return the Binance response."""
        params = {
            "symbol": symbol.upper(),
            "side": side.upper(),
            "type": order_type.upper(),
            "quantity": quantity,
        }

        if order_type.upper() == "LIMIT":
            if price is None:
                raise ValueError("Price is required for LIMIT orders.")
            params.update({"price": price, "timeInForce": "GTC"})

        logger.info("Submitting Binance order request: %s", params)
        return self._request("POST", "/order", params)
