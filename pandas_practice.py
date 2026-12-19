import pandas as pd

df = pd.read_csv("reviews.csv")
print(df)
print(df.shape)
print(df.columns)
print(df.head(3))

print(df["rating"])
print(df["rating"].mean())
print(df["rating"].max())
print(df["product"].value_counts())
print(df["rating"].min())

low_rating = df[df["rating"] <= 2]
print(low_rating)

print(df.groupby("product")["rating"].mean())