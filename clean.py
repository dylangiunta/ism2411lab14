# Self Reflection Questions
#1. Flag is the most ambiguous because you are keeping bad and inaccurate data with just a marker. 
# I would want more information as to why the values are missing and the impact they could have on analysis before deciding how to handle them. 
#2. Yes, someone who did not know the dataset could understand it because the comments outline what I am doing in simple terms, with a brief explanation
#3. The most important thing I noticed was that 67 rows of data are now missing from the original 4700, which I did not expect. 

import pandas as pd
print("---Exercise 1---")

df = pd.read_csv("data/messy_sales.csv")
print("Raw shape:", df.shape)

df.info()
print("nMissing values:\n", df.isnull().sum())

print("---Exercise 2---")

df.columns = df.columns.str.lower().str.replace(" ", "_")
print("\nCleaned columns:", df.columns.tolist())

print("---Exercise 3---")
# Drop rows with no order_id or order_date (no way to place the order)
# Handled incomplete records by removing rows with important missing values
before = len(df)
df = df.dropna(subset=["order_id", "order_date"])
print(f"Dropped {before -len(df)} rows missing order_id and order_date")

print("---Exercise 4---")
# Fill missing quantity_sold with mean (low % missing, aggregate analysis)
df["quantity_sold"] = df["quantity_sold"].fillna(df["quantity_sold"].mean())

df["unit_price"] = df["unit_price"].str.replace("$", "", regex=False)
df["unit_price"] = df["unit_price"].str.replace(",", "", regex=False).astype(float)
df["quantity_sold"] = df["quantity_sold"].astype(int)
df["order_date"] = pd.to_datetime(df["order_date"], errors="coerce")
bad_dates = df["order_date"].isnull().sum()
print(f"Unparseable dates: {bad_dates}")

print("---Exercise 5---")

print(f"Duplicate rows: {df.duplicated().sum()}")
df = df.drop_duplicates()
df["revenue"] = (df["unit_price"] * df["quantity_sold"]).round(2)

print("---Exercise 6---")

print("\nDescriptive stats after cleaning:")
print(df.describe())

print("---Exercise 7---")

df.to_csv("data/clean_sales.csv", index=False)
print("\nSaved clean_sales.csv")