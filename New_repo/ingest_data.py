import csv
import sqlite3
from pathlib import Path


DB_PATH = Path("ecommerce.db")
CSV_FILES = {
    "products": ("products.csv", ["product_id", "name", "price"]),
    "users": ("users.csv", ["user_id", "username", "email"]),
    "orders": ("orders.csv", ["order_id", "user_id", "order_date", "status"]),
    "order_items": ("order_items.csv", ["order_item_id", "order_id", "product_id", "quantity"]),
    "reviews": ("reviews.csv", ["review_id", "product_id", "user_id", "rating"]),
}


CREATE_STATEMENTS = {
    "products": """
        CREATE TABLE IF NOT EXISTS products (
            product_id INTEGER PRIMARY KEY,
            name TEXT NOT NULL,
            price REAL NOT NULL
        )
    """,
    "users": """
        CREATE TABLE IF NOT EXISTS users (
            user_id INTEGER PRIMARY KEY,
            username TEXT NOT NULL,
            email TEXT NOT NULL
        )
    """,
    "orders": """
        CREATE TABLE IF NOT EXISTS orders (
            order_id INTEGER PRIMARY KEY,
            user_id INTEGER NOT NULL,
            order_date TEXT NOT NULL,
            status TEXT NOT NULL,
            FOREIGN KEY (user_id) REFERENCES users(user_id)
        )
    """,
    "order_items": """
        CREATE TABLE IF NOT EXISTS order_items (
            order_item_id INTEGER PRIMARY KEY,
            order_id INTEGER NOT NULL,
            product_id INTEGER NOT NULL,
            quantity INTEGER NOT NULL,
            FOREIGN KEY (order_id) REFERENCES orders(order_id),
            FOREIGN KEY (product_id) REFERENCES products(product_id)
        )
    """,
    "reviews": """
        CREATE TABLE IF NOT EXISTS reviews (
            review_id INTEGER PRIMARY KEY,
            product_id INTEGER NOT NULL,
            user_id INTEGER NOT NULL,
            rating INTEGER NOT NULL,
            FOREIGN KEY (product_id) REFERENCES products(product_id),
            FOREIGN KEY (user_id) REFERENCES users(user_id)
        )
    """,
}


def create_tables(conn: sqlite3.Connection):
    with conn:
        for ddl in CREATE_STATEMENTS.values():
            conn.execute(ddl)


def load_csv_rows(csv_path: Path):
    with open(csv_path, newline="", encoding="utf-8") as csvfile:
        reader = csv.reader(csvfile)
        headers = next(reader, None)
        return headers, list(reader)


def insert_data(conn: sqlite3.Connection, table: str, rows):
    if not rows:
        return
    placeholders = ",".join(["?"] * len(rows[0]))
    query = f"INSERT OR REPLACE INTO {table} VALUES ({placeholders})"
    with conn:
        conn.executemany(query, rows)


def main():
    missing_files = [csv_name for csv_name, _ in CSV_FILES.values() if not Path(csv_name).exists()]
    if missing_files:
        raise FileNotFoundError(f"Missing CSV files: {', '.join(missing_files)}")

    conn = sqlite3.connect(DB_PATH)
    try:
        create_tables(conn)
        for table, (csv_name, expected_headers) in CSV_FILES.items():
            headers, rows = load_csv_rows(Path(csv_name))
            if headers and headers != expected_headers:
                raise ValueError(f"{csv_name} headers {headers} do not match expected {expected_headers}")
            insert_data(conn, table, rows)
        print(f"Data ingested into {DB_PATH}")
    finally:
        conn.close()


if __name__ == "__main__":
    main()

