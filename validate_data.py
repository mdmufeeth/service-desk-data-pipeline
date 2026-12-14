import pandas as pd

# Load the cleaned dataset
df = pd.read_csv("data/processed/cleaned_tickets.csv")

# Check dataset dimensions
print("Dataset shape:", df.shape)

# Check column names
print("\nColumns:")
print(df.columns.tolist())

# Check missing values
print("\nMissing values:")
print(df.isnull().sum())

# Check data types
print("\nData types:")
print(df.dtypes)

# Display first 5 records
print("\nFirst 5 records:")
print(df.head())
