import pandas as pd

df = pd.read_csv("data/customer_support.csv")

print("Rows:", len(df))
print("Columns:", df.columns.tolist())

print("\nSample question:")
print(df.iloc[0]["instruction"])

print("\nSample answer:")
print(df.iloc[0]["response"])

print("\nMissing values:")
print(df.isnull().sum())
