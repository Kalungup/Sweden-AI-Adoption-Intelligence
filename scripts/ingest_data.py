
from pathlib import Path

import pandas as pd
from sqlalchemy import create_engine, text

# Project paths
BASE_DIR = Path(__file__).resolve().parent.parent

CSV_PATH = BASE_DIR / "data" / "raw" / "scb_generative_ai_usage.csv"

DB_PATH = BASE_DIR / "data" / "processed" / "sweden_ai_adoption.db"

# Read CSV
df = pd.read_csv(
    CSV_PATH,
    skiprows=2,
    encoding="cp1252",
    na_values=[".."]
)

# Validate structure
if len(df.columns) != 6:
    raise ValueError(f"Expected 6 columns, found {len(df.columns)}")

# Rename columns
df.columns = [
    "internet_activity",
    "sex",
    "study_domain",
    "year_2024",
    "year_2025",
    "year_2026"
]

# Convert numerical columns
for column in ["year_2024", "year_2025", "year_2026"]:
    df[column] = pd.to_numeric(df[column], errors="coerce")

# Connect to SQLite
engine = create_engine(f"sqlite:///{DB_PATH}")

# Load into database
df.to_sql(
    "ai_adoption_wide",
    con=engine,
    if_exists="replace",
    index=False
)

# Validate import
with engine.connect() as connection:

    count = connection.execute(
        text("SELECT COUNT(*) FROM ai_adoption_wide")
    ).scalar()

    print("Records imported:", count)

    result = connection.execute(
        text("SELECT * FROM ai_adoption_wide LIMIT 5")
    )

    for row in result:
        print(row)

print("\nData ingestion completed!")
