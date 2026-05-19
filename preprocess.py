

import argparse
import pandas as pd
import os

# ==========================================
# ARGUMENT PARSER
# ==========================================

parser = argparse.ArgumentParser()

parser.add_argument(
    "--input_data",
    type=str,
    default="pizza_sales.csv"
)

parser.add_argument(
    "--output_data",
    type=str,
    default="./"
)

args, unknown = parser.parse_known_args()

# ==========================================
# LOAD DATA
# ==========================================

df = pd.read_csv(args.input_data)

# ==========================================
# DATA CLEANING
# ==========================================

df.drop_duplicates(inplace=True)

df.dropna(inplace=True)

# ==========================================
# FEATURE ENGINEERING
# ==========================================

df['order_time'] = pd.to_datetime(
    df['order_date'].astype(str) + ' ' + df['order_time'].astype(str),
    format='mixed',
    dayfirst=True
)

df.drop('order_date', axis=1, inplace=True)

df['order_month'] = df['order_time'].dt.month_name()

df['revenue'] = df['quantity'] * df['unit_price']

def classify_time(hour):

    if 6 <= hour < 12:
        return 'Morning'

    elif 12 <= hour < 17:
        return 'Afternoon'

    else:
        return 'Evening'

df['time_of_day'] = df['order_time'].dt.hour.apply(classify_time)

# ==========================================
# SAVE OUTPUT
# ==========================================

output_path = os.path.join(
    args.output_data,
    "processed_pizza_sales.csv"
)

df.to_csv(output_path, index=False)

print("Preprocessing completed successfully!")

