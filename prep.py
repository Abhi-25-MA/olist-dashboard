import pandas as pd
from pathlib import Path

RAW = Path("data/raw")
OUT = Path("data/clean")
OUT.mkdir(parents=True, exist_ok=True)

# ---------- 1. Load ----------
date_cols = [
    "order_purchase_timestamp",
    "order_approved_at",
    "order_delivered_carrier_date",
    "order_delivered_customer_date",
    "order_estimated_delivery_date",
]
orders = pd.read_csv(RAW / "olist_orders_dataset.csv", parse_dates=date_cols)
items = pd.read_csv(RAW / "olist_order_items_dataset.csv")
pay = pd.read_csv(RAW / "olist_order_payments_dataset.csv")
reviews = pd.read_csv(RAW / "olist_order_reviews_dataset.csv")
cust = pd.read_csv(RAW / "olist_customers_dataset.csv")
prod = pd.read_csv(RAW / "olist_products_dataset.csv")
trans = pd.read_csv(RAW / "product_category_name_translation.csv")

# ---------- 2. Aggregate to one row per order ----------
items_agg = (
    items.groupby("order_id")
    .agg(
        revenue=("price", "sum"),
        freight=("freight_value", "sum"),
        n_items=("order_item_id", "max"),
    )
    .reset_index()
)

# Main payment type = the payment with the highest value in that order
pay_main = (
    pay.sort_values("payment_value", ascending=False)
    .drop_duplicates("order_id")[["order_id", "payment_type"]]
)

review_agg = reviews.groupby("order_id", as_index=False)["review_score"].mean()

# Category of the first item in each order (English name)
cat = (
    items.sort_values("order_item_id")
    .drop_duplicates("order_id")[["order_id", "product_id"]]
    .merge(prod[["product_id", "product_category_name"]], on="product_id", how="left")
    .merge(trans, on="product_category_name", how="left")
)
cat["category"] = cat["product_category_name_english"].fillna("unknown")
cat = cat[["order_id", "category"]]

# ---------- 3. Merge ----------
df = (
    orders.merge(
        cust[["customer_id", "customer_unique_id", "customer_state"]],
        on="customer_id",
        how="left",
    )
    .merge(items_agg, on="order_id", how="left")
    .merge(pay_main, on="order_id", how="left")
    .merge(review_agg, on="order_id", how="left")
    .merge(cat, on="order_id", how="left")
)
df["revenue"] = df["revenue"].fillna(0)
df["freight"] = df["freight"].fillna(0)

# ---------- 4. Derived columns ----------
p = df["order_purchase_timestamp"]
deliv = df["order_delivered_customer_date"]
est = df["order_estimated_delivery_date"]

df["purchase_month"] = p.dt.to_period("M").dt.to_timestamp()
df["delivered_month"] = deliv.dt.to_period("M").dt.to_timestamp()
df["weekday"] = p.dt.day_name().str[:3]  # Mon, Tue, ...
df["delivery_days"] = (deliv - p).dt.total_seconds() / 86400
df["estimated_days"] = (est - p).dt.total_seconds() / 86400
df["approval_hours"] = (df["order_approved_at"] - p).dt.total_seconds() / 3600
df["is_late"] = (deliv > est).astype(float).where(deliv.notna())

# ---------- 5. Keep the months with reliable data ----------
df = df[(p >= "2017-01-01") & (p < "2018-09-01")]

# ---------- 6. Save ----------
cols = [
    "order_id", "customer_unique_id", "customer_state", "order_status",
    "order_purchase_timestamp", "order_delivered_customer_date",
    "purchase_month", "delivered_month", "weekday",
    "revenue", "freight", "n_items", "payment_type", "review_score", "category",
    "delivery_days", "estimated_days", "approval_hours", "is_late",
]
df[cols].to_csv(OUT / "orders_clean.csv", index=False)
print("Saved:", df.shape)