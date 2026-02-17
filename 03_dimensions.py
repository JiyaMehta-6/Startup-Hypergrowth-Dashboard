import pandas as pd

df = pd.read_csv("data/processed/fact_unicorns.csv")

investor_bridge = (
    df[["Company", "Select_Investors"]]
    .dropna()
    .assign(Investor=lambda x: x["Select_Investors"].str.split(", "))
    .explode("Investor")
)

investor_bridge["Investor"] = investor_bridge["Investor"].str.strip()

investor_bridge.to_csv(
    "data/processed/investor_bridge.csv",
    index=False
)

print("✅ 02_dimensions.py completed successfully")
print(f"📄 Output written")
