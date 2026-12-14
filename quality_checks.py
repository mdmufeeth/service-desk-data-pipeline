
import pandas as pd

# Load the original dataset
df = pd.read_csv("data/raw/all_tickets.csv")

# 1. Check completely duplicate rows
full_duplicates = df.duplicated().sum()

print("Completely duplicate rows:", full_duplicates)

# 2. Check duplicate ticket descriptions
body_duplicates = df["body"].duplicated().sum()

print("Duplicate ticket descriptions:", body_duplicates)

# 3. Check missing titles
missing_titles = df["title"].isnull().sum()

print("Missing titles:", missing_titles)

# 4. Check empty titles
empty_titles = df["title"].str.strip().eq("").sum()

print("Empty titles:", empty_titles)
