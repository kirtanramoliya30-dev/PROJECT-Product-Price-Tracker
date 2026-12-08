from config import PRODUCT_NAME, TARGET_PRICE, ASIN
from data_manager import save_prices
from price_tracker import compare_prices
from scraper import fetch_amazon_price

amazon_price = fetch_amazon_price(f"https://www.amazon.in/dp/{ASIN}")

print("Extracted Amazon price:", amazon_price)

prices = {
    "Amazon": amazon_price,
    "Flipkart": None,
    "Bajaao": 33500,
}

save_prices(prices)

result = compare_prices(prices, TARGET_PRICE)

if result is None:
    print("No prices available.")
else:
    print(f"Product: {PRODUCT_NAME}")
    print(f"Cheapest: {result['cheapest_retailer']} at Rs. {result['cheapest_price']}")
    print(f"Most expensive: {result['expensive_retailer']} at Rs. {result['expensive_price']}")
    print(f"Difference: Rs. {result['difference']}")

    if result["target_reached"]:
        print("Target price reached!")
    else:
        print("Target price not reached yet.")

