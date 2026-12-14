#1. loading

import pandas as pd
from snowflake.snowpark.context import get_active_session

session = get_active_session()
df = session.table("WORKS.MY_WORK_SCHEMA.ORDERS_CLEAN").to_pandas()
df.columns = df.columns.str.lower()

#2. inspecting

# print(df.dtypes)
# print(df.isnull().sum())
# print(df.duplicated().sum())

# 3. cleaning
text_cols = ["market", "order_region", "order_country", "shipping_mode",
             "delivery_status", "order_status", "customer_segment",
             "category_name", "department_name", "product_name"]
for c in text_cols:
    df[c] = df[c].astype(str).str.strip()

# Tranform

df["delay_days"] = df["days_for_shipping_real"] - df["days_for_shipment_scheduled"]
df["customer_fullname"] = df["customer_fname"].fillna("") + " " + df["customer_lname"].fillna("")


# -----------insights------------
total_revenue = df['order_item_total'].sum()
total_profit = df["order_profit_per_order"].sum()
late_delivery_percent = df['late_delivery_risk'].mean()*100
print("total orders:", df["order_id"].nunique())
print("total customers:", df["customer_id"].nunique())

# -------------KPIs--------------

# 1. total sales in each market
result_market = df.groupby('market') \
    .agg(Total_Sales=('sales', 'sum')) \
    .sort_values('Total_Sales', ascending=False).reset_index()
print(result_market)

# 2. late delivery % in each shipping mode
result_ship = df.groupby('shipping_mode') \
    .agg(Late_Pct=('late_delivery_risk', 'mean')) \
    .sort_values('Late_Pct', ascending=False).reset_index()
print(result_ship)

# 3. top 5 categories by profit
result_cat = df.groupby('category_name') \
    .agg(Total_Profit=('order_profit_per_order', 'sum')) \
    .sort_values('Total_Profit', ascending=False).reset_index()
print(result_cat.head(5))
