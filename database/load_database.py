
import pandas as pd
import sqlite3
from pathlib import Path

# Project folder
BASE_DIR = Path(__file__).resolve().parent.parent

# File locations
excel_file = BASE_DIR / "data" / "india_population_cleaned.xlsx"
database_file = BASE_DIR / "database" / "datapulse.db"

# Read cleaned Excel data
df = pd.read_excel(excel_file)

# Connect to database
connection = sqlite3.connect(database_file)

# Store data in SQL table
df.to_sql(
    "india_population",
    connection,
    if_exists="replace",
    index=False
)

# Check inserted records
cursor = connection.cursor()

cursor.execute("SELECT COUNT(*) FROM india_population")

total_records = cursor.fetchone()[0]

print("DATAPULSE DATABASE")
print("-" * 35)
print("Total records stored:", total_records)
print("Database created successfully!")

connection.close()
