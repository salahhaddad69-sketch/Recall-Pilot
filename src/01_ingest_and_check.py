r"""
Step 1 - Data ingestion and quality check (Olist capstone, Option B).

What it does:
  1. Loads the Olist CSV files from data/raw/ into one DuckDB database file.
  2. Prints row counts and missing values per table (quality check).
  3. Builds ONE clean table: one row per delivered order, with the "late" label
     and the raw fields we need at carrier handoff (Option B).
  4. Saves that table to data/processed/orders_base.parquet for EDA.

How to run (from the repository root):
  pip install -r requirements.txt
  python src/01_ingest_and_check.py

The CSV files are committed in data/raw/. To read them from another folder, set OLIST_RAW_DIR, e.g.
  set OLIST_RAW_DIR=C:\AI PM project\datasets\archive      (Windows)
"""
import os
from pathlib import Path
import duckdb

RAW = Path(os.environ.get("OLIST_RAW_DIR", "data/raw"))
OUT = Path("data/processed")
OUT.mkdir(parents=True, exist_ok=True)

# File name on Kaggle -> short table name we use in SQL
FILES = {
    "orders": "olist_orders_dataset.csv",
    "items": "olist_order_items_dataset.csv",
    "customers": "olist_customers_dataset.csv",
    "sellers": "olist_sellers_dataset.csv",
    "products": "olist_products_dataset.csv",
    "geo": "olist_geolocation_dataset.csv",
    "cat_en": "product_category_name_translation.csv",
    "reviews": "olist_order_reviews_dataset.csv",  # business case ONLY, never a model input
}

con = duckdb.connect("data/olist.duckdb")

# ---------- 1. Load ----------
print("\n=== 1. Loading CSV files ===")
for table, fname in FILES.items():
    path = RAW / fname
    if not path.exists():
        print(f"  MISSING: {fname}  -> download it into {RAW}/")
        continue
    con.execute(f"CREATE OR REPLACE TABLE {table} AS SELECT * FROM read_csv_auto('{path.as_posix()}', header=true)")
    n = con.execute(f"SELECT COUNT(*) FROM {table}").fetchone()[0]
    print(f"  {table:<10} {n:>10,} rows   ({fname})")

# ---------- 2. Quality check ----------
print("\n=== 2. Missing values per column (only columns with gaps) ===")
for table in FILES:
    try:
        cols = [r[0] for r in con.execute(f"DESCRIBE {table}").fetchall()]
    except duckdb.CatalogException:
        continue
    for c in cols:
        nulls = con.execute(f'SELECT COUNT(*) FROM {table} WHERE "{c}" IS NULL').fetchone()[0]
        if nulls:
            print(f"  {table}.{c}: {nulls:,} missing")

print("\n=== Order status counts ===")
print(con.execute("SELECT order_status, COUNT(*) n FROM orders GROUP BY 1 ORDER BY n DESC").df().to_string(index=False))

# ---------- 3. Build one row per delivered order ----------
print("\n=== 3. Building order-level base table ===")
con.execute("""
CREATE OR REPLACE TABLE orders_base AS
WITH geo_zip AS (            -- one point per zip prefix (raw table has many rows per zip)
    SELECT geolocation_zip_code_prefix AS zip,
           AVG(geolocation_lat) AS lat, AVG(geolocation_lng) AS lng
    FROM geo GROUP BY 1
),
items_agg AS (               -- combine multi-item / multi-seller orders
    SELECT i.order_id,
           COUNT(*)                          AS n_items,
           COUNT(DISTINCT i.seller_id)       AS n_sellers,
           ANY_VALUE(i.seller_id)            AS main_seller_id,   -- refine later if needed
           MAX(i.shipping_limit_date)        AS shipping_limit_date,
           SUM(i.price)                      AS order_value,
           SUM(i.freight_value)              AS freight_total,
           SUM(p.product_weight_g)           AS total_weight_g,
           SUM(p.product_length_cm * p.product_height_cm * p.product_width_cm) AS total_volume_cm3,
           ANY_VALUE(p.product_category_name) AS main_category
    FROM items i LEFT JOIN products p USING (product_id)
    GROUP BY 1
)
SELECT o.order_id,
       o.order_purchase_timestamp,
       o.order_approved_at,
       o.order_delivered_carrier_date,
       o.order_estimated_delivery_date,
       o.order_delivered_customer_date,              -- LABEL ONLY, drop before modelling
       a.*  EXCLUDE (order_id),
       c.customer_state, c.customer_zip_code_prefix,
       s.seller_state,   s.seller_zip_code_prefix,
       gc.lat AS cust_lat, gc.lng AS cust_lng,
       gs.lat AS sell_lat, gs.lng AS sell_lng,
       -- LABEL: compare dates only (estimate has no time of day)
       CAST(CAST(o.order_delivered_customer_date AS DATE) > CAST(o.order_estimated_delivery_date AS DATE) AS INT) AS is_late
FROM orders o
JOIN items_agg a       USING (order_id)
JOIN customers c       USING (customer_id)
LEFT JOIN sellers s    ON s.seller_id = a.main_seller_id
LEFT JOIN geo_zip gc   ON gc.zip = c.customer_zip_code_prefix
LEFT JOIN geo_zip gs   ON gs.zip = s.seller_zip_code_prefix
WHERE o.order_status = 'delivered'
  AND o.order_delivered_carrier_date  IS NOT NULL
  AND o.order_delivered_customer_date IS NOT NULL
  AND o.order_estimated_delivery_date IS NOT NULL
  AND o.order_delivered_carrier_date  >= o.order_purchase_timestamp   -- drop impossible timestamps
  AND o.order_delivered_customer_date >= o.order_purchase_timestamp
""")

summary = con.execute("""
    SELECT COUNT(*) AS orders,
           ROUND(AVG(is_late) * 100, 2) AS late_pct,
           MIN(order_purchase_timestamp) AS first_order,
           MAX(order_purchase_timestamp) AS last_order,
           SUM(CASE WHEN cust_lat IS NULL OR sell_lat IS NULL THEN 1 ELSE 0 END) AS missing_geo
    FROM orders_base
""").df()
print(summary.to_string(index=False))

# ---------- 4. Save ----------
out_file = OUT / "orders_base.parquet"
con.execute(f"COPY orders_base TO '{out_file.as_posix()}' (FORMAT PARQUET)")
print(f"\nSaved: {out_file}  -> open it in your EDA notebook with pandas.read_parquet()")
con.close()
