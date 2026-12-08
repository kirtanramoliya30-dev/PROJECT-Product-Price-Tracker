import unittest
from price_tracker import compare_prices


class TestPriceTracker(unittest.TestCase):

    def test_cheapest_retailer(self):
        prices = {
            "Amazon": 32999,
            "Flipkart": 34999,
            "Bajaao": 33500
        }

        result = compare_prices(prices, 33000)

        self.assertEqual(result["cheapest_retailer"], "Amazon")
        self.assertEqual(result["cheapest_price"], 32999)

    def test_none_price_is_ignored(self):
        result = compare_prices(
            {"Amazon": 32999, "Flipkart": None, "Bajaao": 33500},
            33000,
        )

        self.assertEqual(result["cheapest_retailer"], "Amazon")
        self.assertEqual(result["difference"], 501)


if __name__ == "__main__":
    unittest.main()