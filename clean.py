
import pandas as pd

print("--- Exercise 1 ---")

df = pd.read_csv("data/messy_sales.csv")

print(df.info())
print(df.isnull().sum())
