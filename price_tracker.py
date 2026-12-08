prices = {
    "Amazon": 32999,
    "Flipkart": None,
    "Bajaao": 33500,
}
def compare_prices(prices, target_price):
    valid_prices = {
        retailer: price
        for retailer, price in prices.items()
        if price is not None
    }
    if not valid_prices: 
        return None
    else:
        cheapest_retailer = min(valid_prices, key=valid_prices.get)
        exp_retailer = max(valid_prices, key=valid_prices.get)
        cheapest_price = min(valid_prices.values())
        exp_price = max(valid_prices.values())
        difference = exp_price-cheapest_price

        target_reached = cheapest_price <= target_price
        return {
            "cheapest_retailer": cheapest_retailer,
            "cheapest_price": cheapest_price,
            "expensive_retailer": exp_retailer,
            "expensive_price": exp_price,
            "difference": difference,
            "target_reached": target_reached
        }