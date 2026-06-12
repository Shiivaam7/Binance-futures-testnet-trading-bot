import unittest

from bot.exceptions import ValidationError
from bot.validators import validate_order_params, validate_symbol


class ValidatorsTestCase(unittest.TestCase):
    def test_validate_symbol_accepts_valid_usdt_pair(self) -> None:
        self.assertEqual(validate_symbol("btcusdt"), "BTCUSDT")

    def test_validate_symbol_rejects_invalid_symbol(self) -> None:
        with self.assertRaises(ValidationError):
            validate_symbol("invalid")

    def test_validate_order_params_rejects_zero_quantity(self) -> None:
        with self.assertRaises(ValidationError):
            validate_order_params("BTCUSDT", "BUY", "MARKET", 0)

    def test_validate_order_params_rejects_non_positive_limit_price(self) -> None:
        with self.assertRaises(ValidationError):
            validate_order_params("BTCUSDT", "SELL", "LIMIT", 0.001, 0)


if __name__ == "__main__":
    unittest.main()
