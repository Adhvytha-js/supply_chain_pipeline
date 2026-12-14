# Import python packages
import streamlit as st
import pandas as pd
from snowflake.snowpark.context import get_active_session

session=get_active_session()
df = session.table("WORKS.MY_WORK_SCHEMA.ORDERS_CLEAN").to_pandas()
df.columns = df.columns.str.lower()


# KPIS
Unique_categories=df['category_name'].nunique()
total_revenue=df['order_item_total'].sum()
total_profit=df["order_profit_per_order"].sum()
late_delivery_percent=df['late_delivery_risk'].mean()*100
total_orders= df["order_id"].nunique()
total_customers= df["customer_id"].nunique()

# insights
# 1. total sales in each market
result_market = df.groupby('market') \
    .agg(Total_Sales=('sales', 'sum')) \
    .sort_values('Total_Sales', ascending=False).reset_index()

# 2. late delivery % in each shipping mode
result_ship = df.groupby('shipping_mode') \
    .agg(Late_Pct=('late_delivery_risk', 'mean')) \
    .sort_values('Late_Pct', ascending=False).reset_index()

result_ship['Late_Pct'] = result_ship['Late_Pct'] * 100

# 3. top 5 categories by profit
result_cat = df.groupby('category_name') \
    .agg(Total_Profit=('order_profit_per_order', 'sum')) \
    .sort_values('Total_Profit', ascending=False).reset_index()


# =====================
#       HEADERS
# =====================

st.title('DataCo SMART SUPPLY CHAIN')
st.subheader('A DataSet of Supply Chains used by the company DataCo Global was used for the analysis.')
st.subheader('KPIs')
col1,col2,col3,col4,col5,col6=st.columns(6)
# col1.metric('Unique Categories',Unique_categories)
# col2.metric('Total Revenue',total_revenue)
# col3.metric('Total profit',total_profit)
col1.metric('Total Orders', f"{total_orders:,}")
col2.metric('Total Customers', f"{total_customers:,}")
col3.metric('Unique Categories', Unique_categories)
col4.metric('Total Revenue (M)', f"{total_revenue/1e6:,.1f}")
col5.metric('Total Profit (M)', f"{total_profit/1e6:,.1f}")
col6.metric('Late Delivery %', f"{late_delivery_percent:.1f}%")



# ==============================
# PREPARE CHART AND STREAMLIT
# ==============================



st.write('Total sales in each market')
st.bar_chart(result_market, x='market', y='Total_Sales')

st.write('Late delivery % in each shipping mode')
st.bar_chart(result_ship, x='shipping_mode', y='Late_Pct')

st.write('Top 5 categories by profit')
st.bar_chart(result_cat.head(5), x='category_name', y='Total_Profit')
