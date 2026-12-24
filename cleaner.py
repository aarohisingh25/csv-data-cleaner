import pandas as pd

df=pd.read_csv("data/sample.csv")

print("Original dataset:")
print(df)

print("\nMissing vslues in each column:")
print(df.isna().sum())

df=df.drop_duplicates()
df=df.dropna(subset=["Marks"])
print("\nCleaned Dataset:\n")
print(df)
