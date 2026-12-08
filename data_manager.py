import os
import csv
import datetime
from config import  PRODUCT_NAME, CSV_FILE


def save_prices(prices):
    needs_header = not os.path.exists(CSV_FILE) or os.path.getsize(CSV_FILE) == 0
    today = datetime.datetime.today()
    date = today.strftime("%Y-%m-%d %H:%M")

    os.makedirs(os.path.dirname(CSV_FILE), exist_ok=True)

    with open(CSV_FILE, "a", newline="", encoding="utf-8") as file:
        writer = csv.writer(file) 
        if needs_header:
                writer.writerow(["Date", "Retailer", "Product", "Price"])
        
        for retailer, price in prices.items():
            if price is None:
                continue
            else:
                writer.writerow([
                    date,
                    retailer,
                    PRODUCT_NAME,
                    price
                ])