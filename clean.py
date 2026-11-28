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

# Negative revenue probably means a customer returned something and got their money back.
# A quantity of 9999 is probably a placeholder someone entered by mistake, so I removed those rows.

df = df[df["quantity_sold"] != 9999]

print(df.shape)
