import pandas as pd
from sqlalchemy import create_engine
from pathlib import Path

# CHANGE THESE
username = "root"
password = "Rufus100$"
host = "localhost"
database = "ecommerce_project"

engine = create_engine(f"mysql+mysqlconnector://{username}:{password}@{host}/{database}")

cleaned_path = Path("data/cleaned")

orders = pd.read_csv(cleaned_path / "orders_cleaned.csv")
order_items = pd.read_csv(cleaned_path / "order_items_cleaned.csv")
customers = pd.read_csv(cleaned_path / "customers_cleaned.csv")
products = pd.read_csv(cleaned_path / "products_cleaned.csv")
payments = pd.read_csv(cleaned_path / "payments_cleaned.csv")

orders.to_sql("orders", con=engine, if_exists="replace", index=False)
order_items.to_sql("order_items", con=engine, if_exists="replace", index=False)
customers.to_sql("customers", con=engine, if_exists="replace", index=False)
products.to_sql("products", con=engine, if_exists="replace", index=False)
payments.to_sql("payments", con=engine, if_exists="replace", index=False)

print("All cleaned tables loaded into MySQL successfully.")