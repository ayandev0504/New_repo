import csv
import random
import string
from datetime import datetime, timedelta
from pathlib import Path


OUTPUT_DIR = Path(".")
NUM_PRODUCTS = random.randint(50, 100)
NUM_USERS = random.randint(50, 100)
NUM_ORDERS = random.randint(50, 100)
NUM_ORDER_ITEMS = random.randint(50, 100)
NUM_REVIEWS = random.randint(50, 100)


def random_word(min_len=5, max_len=10):
    length = random.randint(min_len, max_len)
    return "".join(random.choices(string.ascii_letters, k=length)).capitalize()


def random_email(username):
    domains = ["example.com", "shopper.net", "mail.test", "demo.org"]
    return f"{username.lower()}@{random.choice(domains)}"


def random_price():
    return round(random.uniform(5.0, 500.0), 2)


def random_status():
    return random.choice(["pending", "processing", "shipped", "delivered", "cancelled"])


def random_order_date():
    days_ago = random.randint(0, 365)
    timestamp = datetime.now() - timedelta(days=days_ago)
    return timestamp.strftime("%Y-%m-%d")


def write_csv(filename, headers, rows):
    with open(OUTPUT_DIR / filename, "w", newline="", encoding="utf-8") as csvfile:
        writer = csv.writer(csvfile)
        writer.writerow(headers)
        writer.writerows(rows)


def generate_products():
    rows = []
    for pid in range(1, NUM_PRODUCTS + 1):
        name = f"{random_word()} {random.choice(['Widget', 'Gadget', 'Item', 'Product'])}"
        price = random_price()
        rows.append([pid, name, price])
    write_csv("products.csv", ["product_id", "name", "price"], rows)


def generate_users():
    rows = []
    for uid in range(1, NUM_USERS + 1):
        username = f"user{uid}{random_word(3, 5).lower()}"
        email = random_email(username)
        rows.append([uid, username, email])
    write_csv("users.csv", ["user_id", "username", "email"], rows)


def generate_orders():
    rows = []
    for oid in range(1, NUM_ORDERS + 1):
        user_id = random.randint(1, NUM_USERS)
        order_date = random_order_date()
        status = random_status()
        rows.append([oid, user_id, order_date, status])
    write_csv("orders.csv", ["order_id", "user_id", "order_date", "status"], rows)


def generate_order_items():
    rows = []
    for oiid in range(1, NUM_ORDER_ITEMS + 1):
        order_id = random.randint(1, NUM_ORDERS)
        product_id = random.randint(1, NUM_PRODUCTS)
        quantity = random.randint(1, 5)
        rows.append([oiid, order_id, product_id, quantity])
    write_csv("order_items.csv", ["order_item_id", "order_id", "product_id", "quantity"], rows)


def generate_reviews():
    rows = []
    for rid in range(1, NUM_REVIEWS + 1):
        product_id = random.randint(1, NUM_PRODUCTS)
        user_id = random.randint(1, NUM_USERS)
        rating = random.randint(1, 5)
        rows.append([rid, product_id, user_id, rating])
    write_csv("reviews.csv", ["review_id", "product_id", "user_id", "rating"], rows)


def main():
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
    generate_products()
    generate_users()
    generate_orders()
    generate_order_items()
    generate_reviews()
    print("Synthetic CSV files generated.")


if __name__ == "__main__":
    main()

