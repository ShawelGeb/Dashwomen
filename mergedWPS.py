import pandas as pd

df_wps = pd.read_csv("data/WPS_2023.csv", encoding="latin1")
df_gdp = pd.read_csv("data/GDP.csv", encoding="latin1")

# Rename columns for consistency
if "Country Name" in df_gdp.columns:
    df_gdp = df_gdp.rename(columns={"Country": "Country"})
if "Country" not in df_wps.columns:
    df_wps = df_wps.rename(columns={df_wps.columns[0]: "Country"})

# Remove BOM characters and rename columns to 'Country'
df_wps = df_wps.rename(columns={"ï»¿Country": "Country"})
df_gdp = df_gdp.rename(columns={"ï»¿Country": "Country"})

print('WPS columns:', df_wps.columns.tolist())
print('GDP columns:', df_gdp.columns.tolist())

# Merge on 'Country'
wps_gdp = pd.merge(df_wps, df_gdp, on="Country", how="inner")

# Save merged file
wps_gdp.to_csv("data/wps_gdp.csv", index=False)

print(wps_gdp.head())

