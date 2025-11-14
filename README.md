
# Cursor SDLC 30-Minute Challenge

This project was completed as part of a 30-minute development exercise demonstrating a rapid Software Development Life Cycle (SDLC) using the Cursor IDE.

## 📝 Project Overview

The goal was to build a complete, end-to-end data pipeline. The project consists of three main Python scripts:

1.  **`generate_data.py`**: Generates 5 synthetic e-commerce CSV files (products, users, orders, order_items, reviews).
2.  **`ingest_data.py`**: Reads the CSV files, creates a schema, and ingests the data into a local **SQLite** database (`ecommerce.db`).
3.  **`query_data.py`**: Connects to the database and runs a complex SQL query to join multiple tables and generate an output: the total amount spent by each user.

## 🚀 How to Run

To run this project, execute the scripts from your terminal in the following order:

**1. Generate Synthetic Data**
```bash
python generate_data.py

**2. Ingest Data into Database**]
python ingest_data.py

**3. Run Analyis Query**
python query_data.py

Tools Used
IDE: Cursor

Language: Python

Database: SQLite


### ## Cursor AI Prompts Used

Here are the prompts you used for each step of the project:

#### 1. To Generate Synthetic Data (for `generate_data.py`)
> "Write a Python script using the `csv` and `random` libraries to generate 5 synthetic e-commerce CSV files:
> 1. `products.csv` (product_id, name, price)
> 2. `users.csv` (user_id, username, email)
> 3. `orders.csv` (order_id, user_id, order_date, status)
> 4. `order_items.csv` (order_item_id, order_id, product_id, quantity)
> 5. `reviews.csv` (review_id, product_id, user_id, rating)
>
> Generate 50-100 rows of fake data for each file."

#### 2. To Ingest Data into SQLite (for `ingest_data.py`)
> "Write a Python script using the `sqlite3` and `csv` modules to do the following:
> 1. Create and connect to a new database file called `ecommerce.db`.
> 2. Create five tables (products, users, orders, order_items, reviews) with the correct schemas to match my 5 CSV files.
> 3. Read the data from each CSV file and insert it into its corresponding table."

#### 3. To Query the Database (for `query_data.py`)
> "Write a Python script using `sqlite3` to connect to `ecommerce.db`.
>
> Execute an SQL query that joins `users`, `orders`, `order_items`, and `products` to find the **total amount spent by each user**.
>
> Print the user's username and their total spending, sorted from highest to lowest."
Version Control: Git & GitHub
