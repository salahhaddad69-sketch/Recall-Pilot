# Data

**Nothing in this folder is committed except this README.** `data/raw/` and `data/processed/` are git-ignored.

## Source
[Brazilian E-Commerce Public Dataset by Olist](https://www.kaggle.com/datasets/olistbr/brazilian-ecommerce) on Kaggle. Licence: CC BY-NC-SA 4.0. Real, anonymised orders, 2016–2018.

## How to get it
1. Sign in to Kaggle and open the dataset page.
2. Click **Download → Download dataset as zip** (about 45 MB).
3. Unzip the 9 CSV files into `data/raw/`. You can also keep them elsewhere and set `OLIST_RAW_DIR` (see `src/01_ingest_and_check.py`).

## Which files we use (brief, section 4.4)

| File | Use |
|---|---|
| `olist_orders_dataset.csv` | ✅ Required: label and timestamps |
| `olist_order_items_dataset.csv` | ✅ Required: seller, product, `shipping_limit_date`, price, freight |
| `olist_sellers_dataset.csv` | ✅ Required: seller location |
| `olist_customers_dataset.csv` | ✅ Required: customer location |
| `olist_products_dataset.csv` | ✅ Required: weight, size, category |
| `olist_geolocation_dataset.csv` | 🟡 Recommended: distance from postcode prefixes |
| `product_category_name_translation.csv` | 🟡 Display only |
| `olist_order_reviews_dataset.csv` | ⛔ Business case only, never a model input |
| `olist_order_payments_dataset.csv` | ⚪ Not used |

## Generated files (not committed)

| File | Created by |
|---|---|
| `data/olist.duckdb` | `src/01_ingest_and_check.py` |
| `data/processed/orders_base.parquet` | `src/01_ingest_and_check.py`: one row per delivered order with `is_late` |
