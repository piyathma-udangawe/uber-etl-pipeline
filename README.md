# Uber NYC Trip Data – ETL Pipeline (Python + Pandas + SQLite)

This project implements a complete **ETL (Extract, Transform, Load)** pipeline using real Uber NYC trip data.  
It processes ~18 million raw rows, cleans and enriches them, and loads the final dataset into a SQLite database.

##  Tech Stack

- Python
- Pandas
- SQLite
- pathlib

##  ETL Steps

### 1️ Extract (`src/extract.py`)
- Reads multiple Uber CSV files from the `Data/` folder
- Handles all files matching `uber-raw-data-*.csv`
- Combines them into a single DataFrame (18M+ rows)

### 2️ Transform (`src/transform.py`)
- Standardizes column names
- Parses `date_time` column to proper datetime
- Engineers features:
  - `hour`
  - `day`
  - `weekday`
  - `month`
  - `latitude`
  - `longitude`
- Drops invalid / unparsable rows

### 3️ Load (`src/load.py`)
- Writes the cleaned DataFrame (~4.5M rows) into `uber_data.db`
- Creates a table named `uber_trips` in SQLite

### 4️ Pipeline Runner (`src/main.py`)

Run the full pipeline from the project root:

```bash
python3 src/main.py


```

##  Folder Structure

```text
uber_etl_pipeline/
├── Data/               # Raw Uber CSV files
├── src/
│   ├── extract.py      # Extract: read & combine CSVs
│   ├── transform.py    # Transform: clean & feature engineer
│   ├── load.py         # Load: write to SQLite
│   └── main.py         # Pipeline orchestrator
├── uber_data.db        # SQLite database (created by the pipeline)
└── README.md
```

##  Possible Extensions

- Add visualizations (Matplotlib / Power BI / Tableau)
- Turn this into an Airflow DAG
- Build a FastAPI service on top of the SQLite database
