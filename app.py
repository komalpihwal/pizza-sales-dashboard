

import pandas as pd
import plotly.express as px
import plotly.graph_objects as go

# ==========================================
# LOAD DATA
# ==========================================

df = pd.read_csv('processed_pizza_sales.csv')

# ==========================================
# CREATE REVENUE COLUMN
# ==========================================

df['revenue'] = df['quantity'] * df['unit_price']

# ==========================================
# KPI METRICS
# ==========================================

total_revenue = df['revenue'].sum()

total_orders = df['order_id'].nunique()

average_order_value = total_revenue / total_orders

top_pizza = df['pizza_name'].value_counts().idxmax()

print("========== KPI SUMMARY ==========")
print("Total Revenue:", round(total_revenue, 2))
print("Total Orders:", total_orders)
print("Average Order Value:", round(average_order_value, 2))
print("Top Selling Pizza:", top_pizza)

# ==========================================
# CATEGORY SALES CHART
# ==========================================

category_sales = df.groupby('pizza_category')['revenue'].sum().reset_index()

fig1 = px.bar(
    category_sales,
    x='pizza_category',
    y='revenue',
    color='pizza_category',
    title='Revenue by Pizza Category'
)

fig1.show()

# ==========================================
# PIZZA SIZE DISTRIBUTION
# ==========================================

size_sales = df.groupby('pizza_size')['revenue'].sum().reset_index()

fig2 = px.pie(
    size_sales,
    names='pizza_size',
    values='revenue',
    title='Revenue Contribution by Pizza Size'
)

fig2.show()

# ==========================================
# MONTHLY SALES TREND
# ==========================================

monthly_sales = df.groupby('order_month')['revenue'].sum().reset_index()

fig3 = px.line(
    monthly_sales,
    x='order_month',
    y='revenue',
    markers=True,
    title='Monthly Revenue Trend'
)

fig3.show()

# ==========================================
# TIME OF DAY ANALYSIS
# ==========================================

time_sales = df.groupby('time_of_day')['revenue'].sum().reset_index()

fig4 = px.bar(
    time_sales,
    x='time_of_day',
    y='revenue',
    color='time_of_day',
    title='Revenue by Time of Day'
)

fig4.show()

print("Dashboard generated successfully!")

