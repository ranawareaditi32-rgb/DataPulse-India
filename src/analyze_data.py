
import sqlite3
from pathlib import Path
import pandas as pd

# Project location
BASE_DIR = Path(__file__).resolve().parent.parent

# Database location
db_path = BASE_DIR / "database" / "datapulse.db"

# Connect to database
connection = sqlite3.connect(db_path)

# Read population data
df = pd.read_sql_query(
    "SELECT * FROM india_population",
    connection
)

print("=" * 45)
print("       DATAPULSE DATA ANALYTICS")
print("=" * 45)

# Total records
print("\nTotal Records:", len(df))

# Total columns
print("Total Columns:", len(df.columns))

# Column names
print("\nAvailable Columns:")
print(df.columns.tolist())

# Missing values
print("\nMissing Values:")
print(df.isnull().sum())

# Numerical analysis
print("\nNumerical Data Summary:")
print(df.describe())

connection.close()

print("\nAnalysis Completed Successfully!")
