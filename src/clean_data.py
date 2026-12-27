
import pandas as pd
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent

data_folder = BASE_DIR / "data"

input_file = data_folder / "india_population.xlsx"
output_file = data_folder / "india_population_cleaned.xlsx"

# Read Excel dataset
df = pd.read_excel(input_file)

print("DATAPULSE DATA CLEANING")
print("-" * 35)

print("Original rows:", len(df))

# Remove empty rows
df = df.dropna(how="all")

# Remove duplicate rows
df = df.drop_duplicates()

# Check missing values
print("\nMissing values:")
print(df.isnull().sum())

# Save cleaned Excel file
df.to_excel(output_file, index=False)

print("\nCleaned rows:", len(df))
print("Cleaned dataset saved successfully!")
