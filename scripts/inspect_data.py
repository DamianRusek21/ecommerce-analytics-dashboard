import pandas as pd
from pathlib import Path

raw_path = Path("data/raw")

files = list(raw_path.glob("*.csv"))

for file in files:
    print(f"\n{'='*80}")
    print(f"FILE: {file.name}")
    print(f"{'='*80}")

    try:
        df = pd.read_csv(file)
    except UnicodeDecodeError:
        df = pd.read_csv(file, encoding="latin1")

    print("Shape:", df.shape)
    print("\nColumns:")
    print(df.columns.tolist())

    print("\nMissing values:")
    print(df.isnull().sum())

    print("\nFirst 5 rows:")
    print(df.head())

    print("\nData types:")
    print(df.dtypes)