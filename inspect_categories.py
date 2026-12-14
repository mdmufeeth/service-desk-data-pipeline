
import pandas as pd

# Read the original dataset
df = pd.read_csv("data/raw/all_tickets.csv")

# Columns containing numeric category codes
columns = [
    "ticket_type",
    "category",
    "sub_category1",
    "sub_category2",
    "business_service",
    "urgency",
    "impact"
]

# Display unique values and their frequencies
for column in columns:
    print(f"\n--- {column} ---")

    print("Unique values:")
    print(sorted(df[column].unique()))

    print("\nValue counts:")
    print(df[column].value_counts().sort_index())
