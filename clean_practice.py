import pandas as pd

df = pd.read_csv("messy_reviews.csv")
print(df)
print(df.isna().sum())
print(df.duplicated().sum())
print(df.dtypes)

print(df["rating"].dtype)

df = df.drop_duplicates()
df["product"] = df["product"].str.upper()
df["country"] = df["country"].str.upper()
df["rating"] = pd.to_numeric(df["rating"], errors="coerce")
df = df.dropna(subset=["rating"])
df["text"] = df["text"].fillna("No text.")
print(df)
print(df.dtypes)
print(df.shape)
print(df["rating"].mean())

df["is_positive"] = df["rating"] >= 4
print(df)

sorted_df = df.sort_values(by="rating", ascending=False)
print(sorted_df)

print(df["is_positive"].value_counts())

df.to_csv("clean_reviews.csv", index=False)

