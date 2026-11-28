# ISM2411 Lab 14 — Clean a Messy Sales CSV
# Author: Randall McKendry
# Run with: python3 clean.py

# start code for lab 14:
import pandas as pd

print("--- Exercise 1 ---")

# Some order IDs and dates are missing, and unit prices are stored as text instead of numbers. The unit prices need to be converted into numbers before calculating revenue.

df = pd.read_csv("data/messy_sales.csv")

print(df.info())
print(df.isnull().sum())

print("--- Exercise 2 ---")

df.columns = df.columns.str.lower().str.replace(" ", "_")

print(df.columns.tolist())

print("--- Exercise 3 ---")
# I removed orders missing an ID or date because that information is needed. I filled missing quantities with the average so I could keep those sales.

print("Before:", df.shape)

# I removed rows without an order ID or date because those details are needed to identify an order.
df = df.dropna(subset=["order_id", "order_date"])

# I filled missing quantities with the average so I could keep those sales in the dataset.
df["quantity_sold"] = df["quantity_sold"].fillna(df["quantity_sold"].mean())

print("After:", df.shape)
print(df.isnull().sum())

print("--- Exercise 4 ---")

df["order_date"] = pd.to_datetime(df["order_date"], errors="coerce")

print("Invalid dates:", df["order_date"].isnull().sum())

df["unit_price"] = df["unit_price"].str.replace("$", "", regex=False).str.replace(",", "", regex=False).astype(float)

df["unit_price"] = df["unit_price"].fillna(df["unit_price"].mean())

df["quantity_sold"] = df["quantity_sold"].astype(int)

df["revenue"] = (df["unit_price"] * df["quantity_sold"]).round(2)

print(df.dtypes)

print("--- Exercise 5 ---")

print("Duplicates:", df.duplicated().sum())
print("Before:", df.shape)

df = df.drop_duplicates()

print("After:", df.shape)

print("--- Exercise 6 ---")

print(df.describe())

# Negative revenue probably means a customer returned something and got their money back. A quantity of 9999 is probably a placeholder someone entered by mistake, so I removed those rows.

df = df[df["quantity_sold"] != 9999]

print(df.shape)

print("--- Exercise 7 ---")

df.to_csv("data/clean_sales.csv", index=False)

import os
print("Saved to:", os.path.abspath("data/clean_sales.csv"))

saved = pd.read_csv("data/clean_sales.csv")

saved.info()

saved = pd.read_csv("data/clean_sales.csv", parse_dates=["order_date"])

saved.info()


# Reflection Questions:

# 1. Which of the three cleaning decisions — drop, fill, or flag — feels most ambiguous to you? What additional information would you want before making that call on real data?
# Filling missing values is probably the hardest for me because I would not know what the missing number was supposed to be. I would want to know why it was missing before filling it in.

# 2. Look at your comments. If someone who didn't know the dataset read your script, would they understand why you made each decision?
# I think someone could understand my decisions because I explained why I removed certain rows and kept others. I tried to keep my explanations simple.

# 3. After running describe(), what is the most important thing you noticed about this dataset that you did not expect when you first loaded it?
# I did not expect to see a quantity of 9999 or negative revenue. It showed me that some of the data had mistakes, while other unusual numbers were actually customer returns.

