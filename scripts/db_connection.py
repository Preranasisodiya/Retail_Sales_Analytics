import sqlite3

DB_PATH = "data/retail_sales.db"  # global variable

def get_connection():
    try:
        conn = sqlite3.connect(DB_PATH)
        return conn
    except Exception as e:
        print("DB connection error:", e)
