
import pandas as pd
from pathlib import Path

# Find the project folder
BASE_DIR = Path(__file__).resolve().parent.parent

# Find the dataset
data_folder = BASE_DIR / "data"

files = list(data_folder.glob("india_population.*"))

if not files:
    print("Dataset not found!")
else:
    file_path = files[0]

    # Read the dataset
    if file_path.suffix == ".csv":
        df = pd.read_csv(file_path)
    elif file_path.suffix in [".xlsx", ".xls"]:
        df = pd.read_excel(file_path)
    else:
        print("Unsupported file format!")
        raise SystemExit

    print("\nDATAPULSE - INDIA POPULATION DATA")
    print("=" * 40)

    print("\nFirst 5 Records:")
    print(df.head())

    print("\nDataset Information:")
    print(df.info())

    print("\nTotal Rows and Columns:")
    print(df.shape)
