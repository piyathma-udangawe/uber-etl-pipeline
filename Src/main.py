from extract import extract_uber_data
from transform import clean_uber_data
from load import load_to_sqlite

if __name__ == "__main__":
    print("🚕 Starting Uber ETL Pipeline...")

    # Step 1: Extract
    raw_df = extract_uber_data()

    # Step 2: Transform
    cleaned_df = clean_uber_data(raw_df)

    # Step 3: Load
    load_to_sqlite(cleaned_df)

    print("✨ ETL Pipeline Completed Successfully! ✨")
    print("Rows before cleaning:", len(raw_df))
    print("Rows after cleaning:", len(cleaned_df))
    print("\nSample cleaned data:")
    print(cleaned_df.head())
