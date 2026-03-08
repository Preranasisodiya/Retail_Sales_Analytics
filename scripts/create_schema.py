# create_schema.py

from db_connection import get_connection


def create_schema():
    conn = get_connection()
    cursor = conn.cursor()

    # Dimension tables
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS dim_customer (
        customer_id TEXT PRIMARY KEY,
        gender TEXT,
        age INTEGER
    )
    """)

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS dim_product (
        product_id INTEGER PRIMARY KEY AUTOINCREMENT,
        product_category TEXT
    )
    """)

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS dim_date (
        date_id INTEGER PRIMARY KEY AUTOINCREMENT,
        full_date TEXT,
        day INTEGER,
        month INTEGER,
        year INTEGER,
        quarter INTEGER
    )
    """)

    # Fact table
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS fact_sales (
        transaction_id INTEGER PRIMARY KEY,
        customer_id TEXT,
        product_id INTEGER,
        date_id INTEGER,
        quantity INTEGER,
        price_per_unit INTEGER,
        total_amount INTEGER,
        FOREIGN KEY (customer_id) REFERENCES dim_customer(customer_id),
        FOREIGN KEY (product_id) REFERENCES dim_product(product_id),
        FOREIGN KEY (date_id) REFERENCES dim_date(date_id)
    )
    """)

    conn.commit()
    conn.close()

    print("Star schema tables created successfully")


def main():
    create_schema()


if __name__ == "__main__":
    main()
