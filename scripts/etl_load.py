import pandas as pd
from db_connection import get_connection

# ==============================
# EXTRACT
# ==============================
def extract_data():
    try:
        df = pd.read_csv("data/raw/retail_sales_dataset.csv")
        print("✅ Data extracted successfully")
        return df
    except FileNotFoundError:
        print("❌ retail_sales_dataset.csv not found")
        raise
    except Exception as e:
        print("❌ Error while reading CSV:", e)
        raise


# ==============================
# TRANSFORM
# ==============================
def transform_customers(df):
    return df[["Customer ID", "Gender", "Age"]].drop_duplicates()


def transform_products(df):
    return df[["Product Category"]].drop_duplicates()


def transform_dates(df):
    df["Date"] = pd.to_datetime(df["Date"])

    date_df = pd.DataFrame()
    date_df["full_date"] = df["Date"].drop_duplicates()
    date_df["day"] = date_df["full_date"].dt.day
    date_df["month"] = date_df["full_date"].dt.month
    date_df["year"] = date_df["full_date"].dt.year
    date_df["quarter"] = date_df["full_date"].dt.quarter

    return date_df


# ==============================
# LOAD DIMENSIONS
# ==============================
def load_customers(customers_df):
    conn = get_connection()
    cur = conn.cursor()

    query = """
    INSERT OR IGNORE INTO dim_customer (customer_id, gender, age)
    VALUES (?, ?, ?)
    """

    for _, row in customers_df.iterrows():
        cur.execute(query, (
            row["Customer ID"],
            row["Gender"],
            row["Age"]
        ))

    conn.commit()
    conn.close()
    print("✅ Customer dimension loaded")


def load_products(products_df):
    conn = get_connection()
    cur = conn.cursor()

    query = """
    INSERT OR IGNORE INTO dim_product (product_category)
    VALUES (?)
    """

    for _, row in products_df.iterrows():
        cur.execute(query, (row["Product Category"],))

    conn.commit()
    conn.close()
    print("✅ Product dimension loaded")


def load_dates(dates_df):
    conn = get_connection()
    cur = conn.cursor()

    query = """
    INSERT OR IGNORE INTO dim_date
    (full_date, day, month, year, quarter)
    VALUES (?, ?, ?, ?, ?)
    """

    for _, row in dates_df.iterrows():
        cur.execute(query, (
            row["full_date"].strftime("%Y-%m-%d"),
            row["day"],
            row["month"],
            row["year"],
            row["quarter"]
        ))

    conn.commit()
    conn.close()
    print("✅ Date dimension loaded")


# ==============================
# LOAD FACT TABLE
# ==============================
def load_fact_sales(df):
    conn = get_connection()
    cur = conn.cursor()

    # Lookup product_id
    product_map = {
        row[0]: row[1]
        for row in cur.execute(
            "SELECT product_category, product_id FROM dim_product"
        )
    }

    # Lookup date_id
    date_map = {
        row[0]: row[1]
        for row in cur.execute(
            "SELECT full_date, date_id FROM dim_date"
        )
    }

    insert_query = """
    INSERT OR IGNORE INTO fact_sales
    (transaction_id, customer_id, product_id, date_id,
     quantity, price_per_unit, total_amount)
    VALUES (?, ?, ?, ?, ?, ?, ?)
    """

    for _, row in df.iterrows():
        cur.execute(insert_query, (
            row["Transaction ID"],
            row["Customer ID"],
            product_map[row["Product Category"]],
            date_map[row["Date"].strftime("%Y-%m-%d")],
            row["Quantity"],
            row["Price per Unit"],
            row["Total Amount"]
        ))

    conn.commit()
    conn.close()
    print("✅ Fact table loaded")


# ==============================
# MAIN ETL PIPELINE
# ==============================
def main():
    print("🚀 ETL Process Started")

    df = extract_data()

    customers = transform_customers(df)
    products = transform_products(df)
    dates = transform_dates(df)

    load_customers(customers)
    load_products(products)
    load_dates(dates)
    load_fact_sales(df)

    print("🎉 ETL Process Completed Successfully")


if __name__ == "__main__":
    main()
