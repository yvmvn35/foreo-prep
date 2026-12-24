import pandas as pd

df = pd.read_csv("classified.csv")

print(pd.crosstab(df["rating"], df["label"]))

for text in df[df["label"] == "question"]["review_text"]:
    print(text)