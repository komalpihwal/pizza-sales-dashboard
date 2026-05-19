

import argparse
import pandas as pd
import os

# ==========================================
# ARGUMENT PARSER
# ==========================================

parser = argparse.ArgumentParser()

parser.add_argument(
    "--processed_data",
    type=str
)

args, unknown = parser.parse_known_args()

# ==========================================
# LOAD PROCESSED DATA
# ==========================================

file_path = os.path.join(
    args.processed_data,
    "processed_pizza_sales.csv"
)

df = pd.read_csv(file_path)

# ==========================================
# GENERATE SUMMARY
# ==========================================

total_orders = df['order_id'].nunique()

total_revenue = df['revenue'].sum()

top_pizza = df['pizza_name'].value_counts().idxmax()

print("===== PIZZA SALES REPORT =====")

print(f"Total Orders: {total_orders}")

print(f"Total Revenue: ${total_revenue:.2f}")

print(f"Top Selling Pizza: {top_pizza}")

print("Email report generated successfully!")

