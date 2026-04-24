import unittest
import re
from datetime import datetime

# -----------------------------
# Validation functions
# -----------------------------

def validate_symbol(symbol):
    return bool(re.fullmatch(r"[A-Z]{1,7}", symbol))


def validate_chart_type(chart_type):
    return chart_type in ["1", "2"]


def validate_time_series(time_series):
    return time_series in ["1", "2", "3", "4"]


def validate_date(date_text):
    try:
        datetime.strptime(date_text, "%Y-%m-%d")
        return True
    except ValueError:
        return False


# -----------------------------
# UNIT TESTS
# -----------------------------

class TestStockInputs(unittest.TestCase):

    # SYMBOL TESTS
    def test_valid_symbol(self):
        self.assertTrue(validate_symbol("AAPL"))

    def test_invalid_symbol_lowercase(self):
        self.assertFalse(validate_symbol("aapl"))

    def test_invalid_symbol_too_long(self):
        self.assertFalse(validate_symbol("ABCDEFGH"))

    def test_invalid_symbol_numbers(self):
        self.assertFalse(validate_symbol("A1PL"))

    # CHART TYPE TESTS
    def test_valid_chart_type(self):
        self.assertTrue(validate_chart_type("1"))
        self.assertTrue(validate_chart_type("2"))

    def test_invalid_chart_type(self):
        self.assertFalse(validate_chart_type("3"))

    # TIME SERIES TESTS
    def test_valid_time_series(self):
        self.assertTrue(validate_time_series("1"))
        self.assertTrue(validate_time_series("4"))

    def test_invalid_time_series(self):
        self.assertFalse(validate_time_series("0"))

    # START DATE TESTS
    def test_valid_start_date(self):
        self.assertTrue(validate_date("2024-01-01"))

    def test_invalid_start_date(self):
        self.assertFalse(validate_date("01-01-2024"))

    # END DATE TESTS
    def test_valid_end_date(self):
        self.assertTrue(validate_date("2024-12-31"))

    def test_invalid_end_date(self):
        self.assertFalse(validate_date("2024/12/31"))


if __name__ == "__main__":
    unittest.main()
