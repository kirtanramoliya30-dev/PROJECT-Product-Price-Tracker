import re

import requests
from bs4 import BeautifulSoup


def extract_amazon_price(html):
    soup = BeautifulSoup(html, "html.parser")

    price_element = soup.find(
        "input",
        {"name": "items[0.base][customerVisiblePrice][amount]"},
    )
    if price_element:
        try:
            return float(price_element["value"].replace(",", ""))
        except (KeyError, TypeError, ValueError):
            pass

    selectors = (
        "#corePriceDisplay_desktop_feature_div .a-offscreen",
        "#apex_desktop .a-offscreen",
        ".priceToPay .a-offscreen",
        "#tp_price_block_total_price_ww",
    )
    for selector in selectors:
        for element in soup.select(selector):
            text = element.get_text(" ", strip=True)
            match = re.search(r"(?:Rs\.?|INR|₹)?\s*([0-9][0-9,]*(?:\.[0-9]+)?)", text)
            if match:
                try:
                    return float(match.group(1).replace(",", ""))
                except ValueError:
                    continue

    return None


def fetch_amazon_price(url):
    headers = {
        "User-Agent": (
            "Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
            "AppleWebKit/537.36 (KHTML, like Gecko) "
            "Chrome/120.0.0.0 Safari/537.36"
        )
    }

    try:
        response = requests.get(url, headers=headers, timeout=10)
        response.raise_for_status()
        soup = BeautifulSoup(response.text, "html.parser")
        element = soup.find(
            "input",
            {"name": "items[0.base][customerVisiblePrice][amount]"}
        )

        print("Exact price field:", element["value"] if element else "Not found")

        with open("amazon_python.html", "w", encoding="utf-8") as file:
            file.write(response.text)

        print("Status:", response.status_code)
        print("Final URL:", response.url)
        print("HTML length:", len(response.text))
        print("Has customerVisiblePrice:", "customerVisiblePrice" in response.text)

        return extract_amazon_price(response.text)

    except requests.RequestException as error:
        print("Request failed:", error)
        return None
