import pandas as pd
from pathlib import Path

raw_path = Path("data/raw")
cleaned_path = Path("data/cleaned")
cleaned_path.mkdir(parents=True, exist_ok=True)

# Load datasets
orders = pd.read_csv(raw_path / "olist_orders_dataset.csv")
order_items = pd.read_csv(raw_path / "olist_order_items_dataset.csv")
customers = pd.read_csv(raw_path / "olist_customers_dataset.csv")
products = pd.read_csv(raw_path / "olist_products_dataset.csv")
payments = pd.read_csv(raw_path / "olist_order_payments_dataset.csv")
category_translation = pd.read_csv(raw_path / "product_category_name_translation.csv")

# ----------------------------
# Clean orders
# ----------------------------
date_cols = [
    "order_purchase_timestamp",
    "order_approved_at",
    "order_delivered_carrier_date",
    "order_delivered_customer_date",
    "order_estimated_delivery_date"
]

for col in date_cols:
    orders[col] = pd.to_datetime(orders[col], errors="coerce")

orders = orders.drop_duplicates()

# Keep useful columns
orders = orders[
    [
        "order_id",
        "customer_id",
        "order_status",
        "order_purchase_timestamp",
        "order_delivered_customer_date",
        "order_estimated_delivery_date"
    ]
]

# ----------------------------
# Clean order_items
# ----------------------------
order_items["shipping_limit_date"] = pd.to_datetime(order_items["shipping_limit_date"], errors="coerce")
order_items = order_items.drop_duplicates()

order_items = order_items[
    [
        "order_id",
        "order_item_id",
        "product_id",
        "seller_id",
        "shipping_limit_date",
        "price",
        "freight_value"
    ]
]

# ----------------------------
# Clean customers
# ----------------------------
customers = customers.drop_duplicates()

customers = customers[
    [
        "customer_id",
        "customer_unique_id",
        "customer_zip_code_prefix",
        "customer_city",
        "customer_state"
    ]
]

# ----------------------------
# Clean products
# ----------------------------
products = products.drop_duplicates()

products = products[
    [
        "product_id",
        "product_category_name",
        "product_name_lenght",
        "product_description_lenght",
        "product_photos_qty",
        "product_weight_g",
        "product_length_cm",
        "product_height_cm",
        "product_width_cm"
    ]
]

# Merge translation table
products = products.merge(
    category_translation,
    how="left",
    on="product_category_name"
)

# ----------------------------
# Clean payments
# ----------------------------
payments = payments.drop_duplicates()

payments = payments[
    [
        "order_id",
        "payment_sequential",
        "payment_type",
        "payment_installments",
        "payment_value"
    ]
]

# ----------------------------
# Save cleaned files
# ----------------------------
orders.to_csv(cleaned_path / "orders_cleaned.csv", index=False)
order_items.to_csv(cleaned_path / "order_items_cleaned.csv", index=False)
customers.to_csv(cleaned_path / "customers_cleaned.csv", index=False)
products.to_csv(cleaned_path / "products_cleaned.csv", index=False)
payments.to_csv(cleaned_path / "payments_cleaned.csv", index=False)

print("Cleaned files saved to data/cleaned/")