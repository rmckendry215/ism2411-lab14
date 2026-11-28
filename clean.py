# ISM2411 Lab 14 — Clean a Messy Sales CSV
# Author: Randall McKendry
# Run with: python3 clean.py

# start code for lab 14:
import pandas as pd

print("--- Exercise 1 ---")

df = pd.read_csv("data/messy_sales.csv")

print(df.info())
print(df.isnull().sum())

print("--- Exercise 2 ---")

df.columns = df.columns.str.lower().str.replace(" ", "_")

print(df.columns.tolist())

print("--- Exercise 3 ---")

print("Before:", df.shape)

# I removed rows without an order ID or date because those details are needed to identify an order.
df = df.dropna(subset=["order_id", "order_date"])

# I filled missing quantities with the average so I could keep those sales in the dataset.
df["quantity_sold"] = df["quantity_sold"].fillna(df["quantity_sold"].mean())

print("After:", df.shape)
print(df.isnull().sum())
