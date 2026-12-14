import pandas as pd
import os

# 1. Load the original dataset
df = pd.read_csv("data/raw/all_tickets.csv")

print("Original dataset shape:", df.shape)

# 2. Remove unnecessary spaces from text columns
df["title"] = df["title"].str.strip()
df["body"] = df["body"].str.strip()

# 3. Replace missing titles
df["title"] = df["title"].fillna("Untitled ticket")

# 4. Replace empty titles
df.loc[df["title"] == "", "title"] = "Untitled ticket"

# 5. Verify the cleaning
print("\nMissing titles:", df["title"].isnull().sum())
print("Empty titles:", df["title"].eq("").sum())

# 6. Create the processed data folder
os.makedirs("data/processed", exist_ok=True)

# 7. Save the cleaned dataset
df.to_csv("data/processed/cleaned_tickets.csv", index=False)

print("\nCleaned dataset shape:", df.shape)
print("Cleaned dataset saved successfully!")

