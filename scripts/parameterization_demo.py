import sqlite3
from db_connection import get_connection

conn = get_connection()
cursor = conn.cursor()

query = """
CREATE TABLE IF NOT EXISTS demo_sales (
    transaction_id INTEGER,
    customer_id TEXT,
    total_amount INTEGER
)
"""

cursor.execute(query)
conn.commit()
conn.close()

print("Table created successfully")
