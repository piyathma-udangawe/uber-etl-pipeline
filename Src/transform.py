import pandas as pd

def clean_uber_data(df: pd.DataFrame) -> pd.DataFrame:
    """Clean and transform Uber trip data."""

    # ---- 1. Standardize column names ----
    df.columns = (
        df.columns
        .str.strip()
        .str.lower()
        .str.replace(" ", "_")
        .str.replace("/", "_")
    )

    # ---- 2. Convert datetime ----
    df['date_time'] = pd.to_datetime(df['date_time'], errors='coerce')

    # Remove rows where datetime couldn't be parsed
    df = df.dropna(subset=['date_time'])

    # ---- 3. Extract useful time features ----
    df['hour'] = df['date_time'].dt.hour
    df['day'] = df['date_time'].dt.day
    df['weekday'] = df['date_time'].dt.day_name()
    df['month'] = df['date_time'].dt.month

    # ---- 4. Rename lat/lon if needed ----
    if 'lat' in df.columns:
        df['latitude'] = df['lat']
    if 'lon' in df.columns:
        df['longitude'] = df['lon']

    # ---- 5. Drop unnecessary columns ----
    df = df.drop(columns=['lat', 'lon'], errors='ignore')

    # ---- 6. Reset index ----
    df = df.reset_index(drop=True)

    return df


if __name__ == "__main__":
    # Test the transform alone
    sample = pd.DataFrame({
        'Date/Time': ['4/1/2014 00:11:00', '4/1/2014 00:17:00'],
        'Lat': [40.76, 40.76],
        'Lon': [-73.95, -73.99],
        'Base': ['B02512', 'B02512']
    })

    print("Before cleaning:")
    print(sample)

    cleaned = clean_uber_data(sample)
    print("\nAfter cleaning:")
    print(cleaned)
