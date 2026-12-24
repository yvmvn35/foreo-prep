import pandas as pd
from typing import Literal
from dotenv import load_dotenv
from google import genai
from google.genai import types
from pydantic import BaseModel

reviews = pd.read_csv("data/reviews_0-250.csv", index_col=0, low_memory=False)

sample = reviews.dropna(subset=["review_text"]).sample(50, random_state=42)
sample = sample[["rating", "review_text"]].reset_index(drop=True)

print(sample.shape)
print(sample.head())

class Label(BaseModel):
    id: int
    label: Literal["praise", "complaint", "question"]

lines = [f"{i}: {text}" for i, text in sample["review_text"].items()]
prompt = "Classify each review.\n\n" + "\n\n".join(lines)

load_dotenv()
client = genai.Client()

response = client.models.generate_content(
    model="gemini-3.5-flash-lite",
    contents=prompt,
    config=types.GenerateContentConfig(
        response_mime_type="application/json",
        response_schema=list[Label],
    ),
)

labels = {item.id: item.label for item in response.parsed}
sample["label"] = sample.index.map(labels)
sample.to_csv("classified.csv", index=False)
print(sample["label"].value_counts(dropna=False))