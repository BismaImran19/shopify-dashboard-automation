import json
import pandas as pd

# ============================================
# STEP 1: Load the raw JSON file
# ============================================
with open("fake_orders.json", "r") as f:
    data = json.load(f)

orders = data["orders"]
print(f"Loaded {len(orders)} raw orders")


# ============================================
# STEP 2: Flatten — turn line_items into rows
# ============================================
rows = []

for order in orders:
    for item in order["line_items"]:
        rows.append({
            "order_id":        order["order_number"],
            "order_date":      order["created_at"],
            "customer_email":  order["email"],
            "city":            order["shipping_address"]["city"],
            "country":         order["shipping_address"]["country"],
            "status":          order["financial_status"],
            "product":         item["title"],
            "quantity":        item["quantity"],
            "price":           item["price"],
            "revenue":         item["price"] * item["quantity"],
        })

df = pd.DataFrame(rows)
print(f"Flattened into {len(df)} line-item rows")
print(df.head())

# ============================================
# STEP 3: Revenue by Day
# ============================================
revenue_by_day = (
    df.groupby("order_date")["revenue"]
    .sum()
    .reset_index()
    .rename(columns={"order_date": "Date", "revenue": "Total Revenue"})
    .sort_values("Date")
)

print("\n--- REVENUE BY DAY (first 5 rows) ---")
print(revenue_by_day.head())


# ============================================
# STEP 4: Top Products by Revenue
# ============================================
revenue_by_product = (
    df.groupby("product")
    .agg(total_revenue=("revenue", "sum"), units_sold=("quantity", "sum"))
    .reset_index()
    .rename(columns={"product": "Product", "total_revenue": "Revenue", "units_sold": "Units Sold"})
    .sort_values("Revenue", ascending=False)
)

print("\n--- TOP PRODUCTS BY REVENUE ---")
print(revenue_by_product.head())


# ============================================
# STEP 5: Revenue by Region
# ============================================
revenue_by_region = (
    df.groupby("country")["revenue"]
    .sum()
    .reset_index()
    .rename(columns={"country": "Country", "revenue": "Revenue"})
    .sort_values("Revenue", ascending=False)
)

print("\n--- REVENUE BY REGION ---")
print(revenue_by_region)


# ============================================
# STEP 6: Top Customers by Spend
# ============================================
top_customers = (
    df.groupby("customer_email")["revenue"]
    .sum()
    .reset_index()
    .rename(columns={"customer_email": "Customer", "revenue": "Total Spent"})
    .sort_values("Total Spent", ascending=False)
    .head(10)
)

print("\n--- TOP 10 CUSTOMERS ---")
print(top_customers)


# ============================================
# STEP 7: Refund Rate
# ============================================
total_revenue = df["revenue"].sum()
refunded_orders = df[df["status"] == "refunded"]
refund_total = refunded_orders["revenue"].sum()
refund_rate = (refund_total / total_revenue * 100) if total_revenue > 0 else 0

print("\n--- SUMMARY KPIs ---")
print(f"Total Revenue: ${total_revenue:,.2f}")
print(f"Total Orders: {df['order_id'].nunique()}")
print(f"Refund Total: ${refund_total:,.2f}")
print(f"Refund Rate: {refund_rate:.2f}%")

# ============================================
# STEP 8: Save all tables to Excel — one file, multiple tabs
# ============================================
with pd.ExcelWriter("dashboard_output.xlsx", engine="openpyxl") as writer:
    revenue_by_day.to_excel(writer, sheet_name="Revenue by Day", index=False)
    revenue_by_product.to_excel(writer, sheet_name="Top Products", index=False)
    revenue_by_region.to_excel(writer, sheet_name="Revenue by Region", index=False)
    top_customers.to_excel(writer, sheet_name="Top Customers", index=False)

    summary_df = pd.DataFrame([{
        "Total Revenue ($)": round(total_revenue, 2),
        "Total Orders": df["order_id"].nunique(),
        "Avg Order Value ($)": round(total_revenue / df["order_id"].nunique(), 2),
        "Refund Total ($)": round(refund_total, 2),
        "Refund Rate (%)": round(refund_rate, 2),
    }])