import pandas as pd
from pathlib import Path

  
# Paths
  
FACT_PATH = Path("data/processed/fact_unicorns.csv")
INVESTOR_BRIDGE_PATH = Path("data/processed/investor_bridge.csv")
OUTPUT_PATH = Path("data/processed/dim_combined.csv")
OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)

  
# Load Fact and Bridge tables
  
df_fact = pd.read_csv(FACT_PATH)
df_bridge = pd.read_csv(INVESTOR_BRIDGE_PATH)

  
# Hardcoded continent map
  
continent_map = {
    # Africa
    "Algeria":"Africa","Angola":"Africa","Benin":"Africa","Botswana":"Africa","Burkina Faso":"Africa",
    "Burundi":"Africa","Cabo Verde":"Africa","Cameroon":"Africa","Central African Republic":"Africa",
    "Chad":"Africa","Comoros":"Africa","Congo":"Africa","Democratic Republic of the Congo":"Africa",
    "Djibouti":"Africa","Egypt":"Africa","Equatorial Guinea":"Africa","Eritrea":"Africa","Eswatini":"Africa",
    "Ethiopia":"Africa","Gabon":"Africa","Gambia":"Africa","Ghana":"Africa","Guinea":"Africa","Guinea-Bissau":"Africa",
    "Ivory Coast":"Africa","Kenya":"Africa","Lesotho":"Africa","Liberia":"Africa","Libya":"Africa",
    "Madagascar":"Africa","Malawi":"Africa","Mali":"Africa","Mauritania":"Africa","Mauritius":"Africa",
    "Morocco":"Africa","Mozambique":"Africa","Namibia":"Africa","Niger":"Africa","Nigeria":"Africa",
    "Rwanda":"Africa","Sao Tome and Principe":"Africa","Senegal":"Africa","Seychelles":"Africa",
    "Sierra Leone":"Africa","Somalia":"Africa","South Africa":"Africa","South Sudan":"Africa",
    "Sudan":"Africa","Tanzania":"Africa","Togo":"Africa","Tunisia":"Africa","Uganda":"Africa",
    "Zambia":"Africa","Zimbabwe":"Africa",

    # Asia
    "Afghanistan":"Asia","Armenia":"Asia","Azerbaijan":"Asia","Bahrain":"Asia","Bangladesh":"Asia",
    "Bhutan":"Asia","Brunei":"Asia","Cambodia":"Asia","China":"Asia","Georgia":"Asia","India":"Asia",
    "Indonesia":"Asia","Iran":"Asia","Iraq":"Asia","Israel":"Asia","Japan":"Asia","Jordan":"Asia",
    "Kazakhstan":"Asia","Kuwait":"Asia","Kyrgyzstan":"Asia","Laos":"Asia","Lebanon":"Asia","Malaysia":"Asia",
    "Maldives":"Asia","Mongolia":"Asia","Myanmar":"Asia","Nepal":"Asia","North Korea":"Asia","Oman":"Asia",
    "Pakistan":"Asia","Palestine":"Asia","Philippines":"Asia","Qatar":"Asia","Saudi Arabia":"Asia",
    "Singapore":"Asia","South Korea":"Asia","Sri Lanka":"Asia","Syria":"Asia","Taiwan":"Asia",
    "Tajikistan":"Asia","Thailand":"Asia","Timor-Leste":"Asia","Turkmenistan":"Asia","UAE":"Asia",
    "Uzbekistan":"Asia","Vietnam":"Asia","Yemen":"Asia",

    # Europe
    "Albania":"Europe","Andorra":"Europe","Austria":"Europe","Belarus":"Europe","Belgium":"Europe",
    "Bosnia and Herzegovina":"Europe","Bulgaria":"Europe","Croatia":"Europe","Cyprus":"Europe",
    "Czech Republic":"Europe","Denmark":"Europe","Estonia":"Europe","Finland":"Europe","France":"Europe",
    "Germany":"Europe","Greece":"Europe","Hungary":"Europe","Iceland":"Europe","Ireland":"Europe",
    "Italy":"Europe","Kosovo":"Europe","Latvia":"Europe","Liechtenstein":"Europe","Lithuania":"Europe",
    "Luxembourg":"Europe","Malta":"Europe","Moldova":"Europe","Monaco":"Europe","Montenegro":"Europe",
    "Netherlands":"Europe","North Macedonia":"Europe","Norway":"Europe","Poland":"Europe","Portugal":"Europe",
    "Romania":"Europe","Russia":"Europe","San Marino":"Europe","Serbia":"Europe","Slovakia":"Europe",
    "Slovenia":"Europe","Spain":"Europe","Sweden":"Europe","Switzerland":"Europe","Ukraine":"Europe",
    "United Kingdom":"Europe","Vatican City":"Europe",

    # North America
    "Antigua and Barbuda":"North America","Bahamas":"North America","Barbados":"North America",
    "Belize":"North America","Canada":"North America","Costa Rica":"North America","Cuba":"North America",
    "Dominica":"North America","Dominican Republic":"North America","El Salvador":"North America",
    "Grenada":"North America","Guatemala":"North America","Haiti":"North America","Honduras":"North America",
    "Jamaica":"North America","Mexico":"North America","Nicaragua":"North America","Panama":"North America",
    "Saint Kitts and Nevis":"North America","Saint Lucia":"North America","Saint Vincent and the Grenadines":"North America",
    "Trinidad and Tobago":"North America","USA":"North America",

    # South America
    "Argentina":"South America","Bolivia":"South America","Brazil":"South America","Chile":"South America",
    "Colombia":"South America","Ecuador":"South America","Guyana":"South America","Paraguay":"South America",
    "Peru":"South America","Suriname":"South America","Uruguay":"South America","Venezuela":"South America",

    # Oceania
    "Australia":"Oceania","Fiji":"Oceania","Kiribati":"Oceania","Marshall Islands":"Oceania",
    "Micronesia":"Oceania","Nauru":"Oceania","New Zealand":"Oceania","Palau":"Oceania","Papua New Guinea":"Oceania",
    "Samoa":"Oceania","Solomon Islands":"Oceania","Tonga":"Oceania","Tuvalu":"Oceania","Vanuatu":"Oceania",

    # Antarctica
    "Antarctica":"Antarctica"
}

  
# DIM_COUNTRY
  
dim_country = df_fact[["Country"]].drop_duplicates().reset_index(drop=True)
dim_country.insert(0, "Country_ID", dim_country.index + 1)
dim_country["Continent"] = dim_country["Country"].map(continent_map).fillna("Other")

  
# DIM_INDUSTRY
  
dim_industry = df_fact[["Industry"]].drop_duplicates().reset_index(drop=True)
dim_industry.insert(0, "Industry_ID", dim_industry.index + 1)

  
# DIM_YEAR
  
df_fact["Date_Joined"] = pd.to_datetime(df_fact["Date_Joined"], errors="coerce")
df_fact["Year_Joined"] = df_fact["Date_Joined"].dt.year
dim_year = df_fact[["Year_Joined"]].drop_duplicates().sort_values("Year_Joined").reset_index(drop=True)
dim_year.insert(0, "Year_ID", dim_year.index + 1)

  
# DIM_CITY
  
dim_city = df_fact[["City", "Country"]].drop_duplicates().reset_index(drop=True)
dim_city.insert(0, "City_ID", dim_city.index + 1)
dim_city = dim_city.merge(dim_country[["Country_ID", "Country"]], on="Country", how="left")
dim_city = dim_city[["City_ID", "City", "Country_ID"]]

  
# DIM_INVESTOR
  
dim_investor = df_bridge[["Investor"]].drop_duplicates().reset_index(drop=True)
dim_investor.insert(0, "Investor_ID", dim_investor.index + 1)

  
# MAP DIMENSION IDS TO FACT
  
df_fact = df_fact.merge(dim_country[["Country_ID", "Country"]], on="Country", how="left")
df_fact = df_fact.merge(dim_industry[["Industry_ID", "Industry"]], on="Industry", how="left")
df_fact = df_fact.merge(dim_year[["Year_ID", "Year_Joined"]], on="Year_Joined", how="left")
df_fact = df_fact.merge(dim_city[["City_ID", "City"]], on="City", how="left")

# For investors, create one row per company-investor
df_fact = df_fact.merge(df_bridge, on="Company", how="left")
df_fact = df_fact.merge(dim_investor, on="Investor", how="left")

  
# Select final columns
  
final_columns = [
    "Company",
    "Valuation_B",
    "Date_Joined",
    "Country_ID",
    "Industry_ID",
    "Year_ID",
    "City_ID",
    "Investor_ID"
]
df_final = df_fact[final_columns]

  
# Save single combined dimension CSV
  
df_final.to_csv(OUTPUT_PATH, index=False)

print("✅ Combined dim CSV created successfully")
