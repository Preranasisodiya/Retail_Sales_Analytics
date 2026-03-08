# Retail Sales Analytics Project 🚀

**Retail Sales Analytics** is a small end-to-end analytics project demonstrating a simple ETL pipeline, star schema design (dimensions + fact table), and example analysis queries using Python, SQLite, and SQL.

---

## 🔧 Project Structure

- `config/` - Configuration files
  - `db_config.ini` — sample DB connection settings
- `data/`
  - `raw/retail_sales_dataset.csv` — raw CSV dataset used for ETL
  - `processed/` — (empty) for processed outputs
- `logs/` — (intended) for logs
- `scripts/` — Python scripts and entrypoint
  - `trigger.py` — project entrypoint CLI (actions: `create_schema`, `etl`, `all`)
  - `create_schema.py` — creates star schema tables (`dim_customer`, `dim_product`, `dim_date`, `fact_sales`) in SQLite DB
  - `etl_load.py` — main ETL pipeline (extract CSV → transform → load dimensions & fact table)
  - `db_connection.py` — helper to obtain SQLite DB connection (`data/retail_sales.db`)
  - `config_reader.py` — helper to read `config/db_config.ini`
  - `archive/` — archived demo/example scripts (previously `basics.py`, `exception_demo.py`, `modules_demo.py`, `parameterization_demo.py`)
- `sql/analytics_queries.sql` — sample analysis queries (revenue, revenue by product category)
- `README.md` — project documentation

---

## ✅ Prerequisites

- Python 3.8+ (Windows tested)
- Recommended Python packages: `pandas` (used by ETL and demo scripts)

Install with:

```bash
pip install pandas
```

> Tip: Add a `requirements.txt` if you want reproducible installs (not included currently).

---

## ▶️ Quickstart — Run the project

Use the entrypoint `scripts/trigger.py` to run pipeline steps. Examples:

```bash
python scripts/trigger.py --action create_schema
python scripts/trigger.py --action etl
python scripts/trigger.py --action all
```

(You can still run `create_schema.py` or `etl_load.py` directly if you prefer.)

You should see checks and success messages (e.g., "✅ Data extracted successfully", "🎉 ETL Process Completed Successfully").

---

## 🛠 Development notes

- Database: The project uses SQLite via `scripts/db_connection.py` (DB path: `data/retail_sales.db`). If you prefer MySQL/Postgres, update `db_connection.py` and `config/db_config.ini` accordingly.
- `scripts/config_reader.py` shows how to read `config/db_config.ini` (example credentials included). For production, keep secrets out of source control.
- SQL queries for analysis are in `sql/analytics_queries.sql`.

---

## 📌 Tips & Next steps

- Add `requirements.txt` and optionally a virtual environment setup section.
- Add unit/integration tests for the ETL and DB interactions.
- Add a simple script to run the analytics queries and export results.

---

## ✉️ Contact / License

This is sample code for learning and demonstration purposes. Adapt as needed.
