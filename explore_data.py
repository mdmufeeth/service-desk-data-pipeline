
import pandas as pd

# Read the CSV file
df = pd.read_csv("data/raw/all_tickets.csv")

# Display the first 5 rows
print("\nFirst 5 records:")
print(df.head())

# Display the number of rows and columns
print("\nDataset shape:")
print(df.shape)

# Display all column names
print("\nColumn names:")
print(df.columns.tolist())

# Display information about the dataset
print("\nDataset information:")
df.info()

# Check missing values
print("\nMissing values:")
print(df.isnull().sum())
