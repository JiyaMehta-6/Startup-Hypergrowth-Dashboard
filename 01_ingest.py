import pandas as pd
from pathlib import Path

 
# PATHS
 
RAW_PATH = Path("data/raw/unicorns.csv")
PROCESSED_DIR = Path("data/processed")
OUTPUT_PATH = PROCESSED_DIR / "staging_unicorns.csv"

# create output directories if missing
PROCESSED_DIR.mkdir(parents=True, exist_ok=True)

 
# LOAD RAW DATA
 
df = pd.read_csv(RAW_PATH)

 
# COLUMN NORMALIZATION
 
COLUMN_MAP = {
    "Valuation ($B)": "Valuation_B",
    "Date Joined": "Date_Joined",
    "Investors": "Select_Investors",
    "City": "City"
}

df = df.rename(columns=COLUMN_MAP)

 
# SCHEMA ENFORCEMENT (FAIL FAST)
 
expected_cols = {
    "Company",
    "Valuation_B",
    "Date_Joined",
    "Country",
    "City",
    "Industry",
    "Select_Investors"
}

missing = expected_cols - set(df.columns)
if missing:
    raise ValueError(f"Missing columns after normalization: {missing}")

 
# VALUATION CLEANING (CRITICAL)
 
df["Valuation_B"] = (
    df["Valuation_B"]
        .astype(str)
        .str.replace(r"[\$,B]", "", regex=True)
        .str.strip()
)

df["Valuation_B"] = pd.to_numeric(df["Valuation_B"], errors="coerce")

# safety check
if df["Valuation_B"].isna().mean() > 0.9:
    raise ValueError("Valuation_B mostly null — check raw valuation format")

 
# DATE PARSING
 
df["Date_Joined"] = pd.to_datetime(df["Date_Joined"], errors="coerce")

 
# DEDUPLICATION
 
df = df.drop_duplicates(subset=["Company"])

 
# SAVE STAGING LAYER
 
df.to_csv(OUTPUT_PATH, index=False)

print("✅ 01_ingest.py completed successfully")
print(f"📄 Output written to: {OUTPUT_PATH}")
