from scraper import extract_amazon_price

with open("amazon_chrome.html", "r", encoding="utf-8") as file:
    html = file.read()

price = extract_amazon_price(html)

print("Saved HTML price:", price)