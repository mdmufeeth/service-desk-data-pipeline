import pandas as pd
import os

df = pd.read_csv("data/raw/all_tickets.csv")

print("Original dataset shape:", df.shape)

df["title"] = df["title"].str.strip()
df["body"] = df["body"].str.strip()

# Replace missing titles
df["title"] = df["title"].fillna("Untitled ticket")

# Replace empty titles
df.loc[df["title"] == "", "title"] = "Untitled ticket"

print("\nMissing titles:", df["title"].isnull().sum())
print("Empty titles:", df["title"].eq("").sum())

os.makedirs("data/processed", exist_ok=True)

df.to_csv("data/processed/cleaned_tickets.csv", index=False)

print("\nCleaned dataset shape:", df.shape)
print("Cleaned dataset saved successfully!")

