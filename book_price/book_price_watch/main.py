import requests
from bs4 import BeautifulSoup
import csv, json, logging, time, os
from datetime import datetime
import schedule
import pandas as pd
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt

logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(message)s')

def load_config():
    with open("config.json", "r") as f:
        return json.load(f)

def fetch_book_price(url):
    headers = {"User-Agent": "Mozilla/5.0 (BookPriceWatch Project)"}
    try:
        response = requests.get(url, headers=headers, timeout=15)
        if response.status_code != 200:
            print(f"Page Error: {response.status_code}")
            return None, None, None, "Unknown"

        soup = BeautifulSoup(response.content, "html.parser")

        title_tag = soup.select_one("div.product_main h1")
        title = title_tag.get_text(strip=True) if title_tag else "Unknown"

        price_tag = soup.select_one("p.price_color")
        if not price_tag:
            print("Price not found - Book missing")
            return title, None, None, "Unknown"

        price_text = price_tag.get_text(strip=True)
        currency = price_text[0]
        price = float(price_text[1:].replace(",", ""))

        stock_tag = soup.select_one("p.instock.availability")
        if stock_tag:
            txt = stock_tag.get_text(strip=True).lower()
            stock = "In Stock" if "in stock" in txt else "Out of Stock"
        else:
            stock = "Unknown"

        return title, price, currency, stock

    except Exception as e:
        print(f"Fetch Failed: {e}")
        return None, None, None, "Unknown"

def calculate_discount(original, current):
    if original > 0 and current < original:
        return round(((original - current) / original) * 100, 2)
    return 0.0

def save_to_csv(csv_file, date, title, price, currency, url, stock, discount):
    exists = os.path.isfile(csv_file)
    with open(csv_file, "a", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        if not exists:
            w.writerow(["date", "book_title", "price", "currency", "source_url", "stock_status", "discount_percent"])
        w.writerow([date, title, price, currency, url, stock, discount])
    print(f"Saved: {title} - {currency}{price} | Stock: {stock} | Discount: {discount}%")

def generate_graph(csv_file, graph_file):
    try:
        df = pd.read_csv(csv_file)
        if len(df) == 0:
            return
        df['date'] = pd.to_datetime(df['date'])
        plt.figure(figsize=(10, 5))
        plt.plot(df['date'], df['price'], marker='o', color='blue', linewidth=2)
        plt.title(f"Price History - {df['book_title'].iloc[0]}")
        plt.xlabel("Date")
        plt.ylabel(f"Price ({df['currency'].iloc[0]})")
        plt.grid(True, linestyle='--', alpha=0.6)
        plt.xticks(rotation=30)
        plt.tight_layout()
        plt.savefig(graph_file)
        plt.close()
        print(f"Graph saved: {graph_file}")
    except Exception as e:
        print(f"Graph failed: {e}")

def check_price():
    config = load_config()
    url = config["book_url"]
    target = float(config["target_price"])
    original = float(config.get("original_price", 0))

    print(f"\nChecking: {url}")
    title, price, currency, stock = fetch_book_price(url)

    if price is None:
        print("Skipped - Fetch failed, fake 0 price NOT saved")
        return

    if title == "Unknown":
        title = config.get("book_title", "Unknown")
    if not currency:
        currency = config.get("currency", "£")
    if original == 0:
        original = price

    discount = calculate_discount(original, price)
    today = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    save_to_csv(config["csv_file"], today, title, price, currency, url, stock, discount)

    if stock == "Out of Stock":
        print(f"WARNING: {title} is OUT OF STOCK!")
    else:
        print(f"Stock: {stock}")

    if price < target:
        print("="*50)
        print(f"PRICE DROP ALERT!")
        print(f"Book: {title}")
        print(f"Current: {currency}{price} | Target: {currency}{target}")
        print(f"You Save: {discount}% OFF!")
        print(f"Stock: {stock}")
        print("="*50)
    else:
        print(f"No Alert. Current {currency}{price} | Discount {discount}% | Target {currency}{target}")

    generate_graph(config["csv_file"], config.get("graph_file", "price_history.png"))

def start_scheduler():
    print("Auto Scheduler Started - Daily Check")
    print("Stop karne ke liye Ctrl+C dabao")
    check_price()
    schedule.every(1).day.do(check_price)
    while True:
        schedule.run_pending()
        time.sleep(60)

if __name__ == "__main__":
    print("=== BookPrice Watch ===")
    print("1. Manual Check (Once)")
    print("2. Start Auto Scheduler (Daily)")
    choice = input("Choose (1/2): ").strip()
    if choice == "2":
        start_scheduler()
    else:
        check_price()
        print("\nDone! Check price_history.csv aur price_history.png")