# Casio CDP-S110BK Price Tracker

A Python project designed to track and compare the prices of the Casio CDP-S110BK digital piano across online retailers.

## Project Goals

- Retrieve product prices from multiple retailers.
- Compare available prices and identify the cheapest retailer.
- Maintain a historical record of prices using CSV.
- Notify the user when the price reaches the target of ₹33,000.
- Eventually automate daily price checks.

## Technologies Used

- **Python** – Core programming language
- **Requests** – HTTP requests
- **BeautifulSoup4** – HTML parsing
- **CSV** – Price history storage
- **unittest** – Unit testing

## Current Features

- Price comparison between available retailers.
- Handles unavailable prices (`None`).
- Saves available prices with timestamps to a CSV file.
- Extracts prices from supported HTML structures.
- Includes unit tests for price comparison.

## Project Structure

```text
Piano Price Tracker/
├── main.py
├── scraper.py
├── price_tracker.py
├── data_manager.py
├── config.py
├── data/
│   └── piano_prices.csv
└── tests/
    └── test_price_tracker.py
```

## Current Limitations

- Amazon's automated price retrieval is inconsistent.
- Flipkart price retrieval has not been implemented.
- Bajaao's price is currently hardcoded for testing.
- Email notifications are not implemented.
- Daily automated execution is not implemented.

Amazon may return different HTML responses depending on the request. This makes reliable price extraction difficult.

## What I Learned

During development, I worked with:

- Python modules and imports.
- Dictionaries and dictionary comprehensions.
- HTTP requests and response handling.
- HTML parsing with BeautifulSoup.
- CSV file operations.
- Exception handling.
- Unit testing and debugging.
- Separating application logic into reusable functions.

## Project Status

**Paused:** The core comparison and data-storage components work, but reliable and authorised automated access to the required retailer prices remains unresolved.

This project was built as a learning exercise to explore practical Python development and real-world software integration.
