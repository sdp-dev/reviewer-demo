import unittest

from shop.format import format_price


class TestFormatPrice(unittest.TestCase):
    def test_whole_dollars(self):
        self.assertEqual(format_price(1234), "$1,234.00")

    def test_cents(self):
        self.assertEqual(format_price(5.25), "$5.25")

    def test_euro(self):
        self.assertEqual(format_price(10, "EUR"), "€10.00")


if __name__ == "__main__":
    unittest.main()
