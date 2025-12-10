import pandas as pd
from pathlib import Path

# Path to the Data folder (…/uber_etl_pipeline/Data)
DATA_DIR = Path(__file__).resolve().parent.parent / "Data"


def get_uber_files():
    """Return only Uber raw CSV files inside the Data folder."""
    print("👉 Looking for CSV files in:", DATA_DIR)

    # ONLY pick files like uber-raw-data-apr14.csv, may14, etc.
    csv_files = sorted(DATA_DIR.glob("uber-raw-data-*.csv"))

    print("👉 Found", len(csv_files), "Uber CSV files:")
    for f in csv_files:
        print("   •", f.name)
    return csv_files


def extract_uber_data() -> pd.DataFrame:
    """Read and combine all Uber CSV files."""
    files = get_uber_files()

    if not files:
        raise FileNotFoundError(f"No Uber CSV files found in {DATA_DIR}")

    dataframes = []
    for file in files:
        print(f"📄 Reading: {file.name}")
        # encoding="latin1" avoids Unicode issues if any weird chars appear
        df = pd.read_csv(file, encoding="latin1")
        dataframes.append(df)

    combined = pd.concat(dataframes, ignore_index=True)
    return combined


if __name__ == "__main__":
    print("✅ Running extract_uber_data() ...")
    df = extract_uber_data()
    print("✅ Total rows extracted:", len(df))
    print("✅ Preview:")
    print(df.head())
