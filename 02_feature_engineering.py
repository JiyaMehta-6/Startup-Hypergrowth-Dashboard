import pandas as pd
from pathlib import Path

 
# paths
 
INPUT_PATH = Path("data/processed/staging_unicorns.csv")
OUTPUT_PATH = Path("data/processed/fact_unicorns.csv")

 
# load
 
df = pd.read_csv(INPUT_PATH)

 
# validation (fail fast)
 
required_cols = {
    "Company",
    "Valuation_B",
    "Date_Joined",
    "Country",
    "City",
    "Industry",
    "Select_Investors"
}

missing = required_cols - set(df.columns)
if missing:
    raise ValueError(f"Missing required columns: {missing}")

 
# feature engineering
 

# ensure numeric valuation
df["Valuation_B"] = pd.to_numeric(df["Valuation_B"], errors="coerce")

# year joined (time intelligence)
df["Date_Joined"] = pd.to_datetime(df["Date_Joined"], errors="coerce")
df["Year_Joined"] = df["Date_Joined"].dt.year

# valuation tier (executive friendly)
df["Valuation_Tier"] = pd.cut(
    df["Valuation_B"],
    bins=[0, 10, 50, float("inf")],
    labels=["Standard Unicorn", "Deca Unicorn", "Mega Unicorn"]
)

# industry total valuation
industry_total = df.groupby("Industry")["Valuation_B"].transform("sum")

# market dominance index
df["Market_Dominance_Index"] = (
    df["Valuation_B"] / industry_total
)

# country power score
country_total = df.groupby("Country")["Valuation_B"].transform("sum")
country_count = df.groupby("Country")["Company"].transform("count")

df["Country_Power_Score"] = country_total / country_count

 
# persist fact table
 
df.to_csv(OUTPUT_PATH, index=False)
print("✅ 02_feature_engineering.py completed successfully")
print(f"📄 Output written to: {OUTPUT_PATH}")
