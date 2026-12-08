from scraper import fetch_amazon_price

url = "https://www.amazon.in/dp/B091G1HSH2"

price = fetch_amazon_price(url)

print("Live Amazon price:", price)