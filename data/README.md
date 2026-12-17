# Data

The **9 raw Olist CSVs are committed in `data/raw/`** (decision D9), so `git clone` gives you the data. Don't edit them: all cleaning happens in `src/`. Generated files (`data/processed/`, `*.duckdb`) are git-ignored.

## Source
[Brazilian E-Commerce Public Dataset by Olist](https://www.kaggle.com/datasets/olistbr/brazilian-ecommerce) on Kaggle. Licence: CC BY-NC-SA 4.0. Real, anonymised orders, 2016–2018.

## How to get it
Nothing to do: the files come with the repo. They were downloaded from Kaggle on 17 Dec 2026 (dataset version 2, zip 45 MB). To refresh them, download the zip from the Kaggle page and replace the files in `data/raw/`.

Licence note: CC BY-NC-SA 4.0. Non-commercial use only; credit "Olist" and Kaggle as the source.

## Data check (first run, 17 Dec 2026)
| Check | Result |
|---|---|
| Orders | 99,441 (96,478 delivered) |
| Order items / sellers / products | 112,650 / 3,095 / 32,951 |
| Geolocation rows | 1,000,163 |
| Clean delivered orders in `orders_base` | **96,304** |
| Late orders (date-level vs estimate) | **6.78%** |
| Purchase dates | 15 Sep 2016 – 29 Aug 2018 |
| Orders with no seller or customer location | 478 |
| Products with no category | 610 |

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
