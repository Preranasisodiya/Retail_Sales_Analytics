import pandas as pd

try:
    df = pd.read_csv("data/raw/retail_sales_dataset.csv")
    print(df.head())
except FileNotFoundError:
    print("❌ Dataset file not found")
except Exception as e:
    print("❌ Error:", e)
