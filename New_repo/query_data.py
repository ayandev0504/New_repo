import sqlite3
from pathlib import Path


DB_PATH = Path("ecommerce.db")


QUERY = """
SELECT
    u.username,
    ROUND(COALESCE(SUM(oi.quantity * p.price), 0), 2) AS total_spent
FROM users u
LEFT JOIN orders o ON o.user_id = u.user_id
LEFT JOIN order_items oi ON oi.order_id = o.order_id
LEFT JOIN products p ON p.product_id = oi.product_id
GROUP BY u.user_id, u.username
ORDER BY total_spent DESC, u.username ASC;
"""


def main():
    if not DB_PATH.exists():
        raise FileNotFoundError(f"Database file {DB_PATH} not found.")

    conn = sqlite3.connect(DB_PATH)
    try:
        cursor = conn.execute(QUERY)
        rows = cursor.fetchall()
        if not rows:
            print("No data found.")
            return

        print(f"{'Username':<25} | Total Spent")
        print("-" * 45)
        for username, total in rows:
            print(f"{username:<25} | ${total:>10.2f}")
    finally:
        conn.close()


if __name__ == "__main__":
    main()

