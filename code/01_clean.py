from pathlib import Path
import pandas as pd

ROOT = Path(__file__).resolve().parent.parent
RAW = ROOT / "data" / "raw"
FIRST_YEAR, LAST_YEAR = 2000, 2023

def find(folder, prefix):
    return next((RAW / folder).glob(prefix + "*.csv"))

def read_wb(folder, prefix):
    df = pd.read_csv(find(folder, prefix), skiprows=4)
    return df.loc[:, ~df.columns.str.startswith("Unnamed")]

def to_long(df, value_name):
    year_cols = [c for c in df.columns if c.isdigit()]
    long = df.melt(id_vars=["Country Name", "Country Code"],
                   value_vars=year_cols, var_name="year", value_name=value_name)
    long["year"] = long["year"].astype(int)
    return long[long["year"].between(FIRST_YEAR, LAST_YEAR)]

def real_countries(folder, prefix):
    meta = pd.read_csv(find(folder, "Metadata_Country_" + prefix))
    return set(meta.loc[meta["Region"].notna(), "Country Code"])

income_wide = read_wb("income", "API_NY.GDP.PCAP.CD")
credit_wide = read_wb("credit", "API_FS.AST.PRVT.GD.ZS")
countries = real_countries("income", "API_NY.GDP.PCAP.CD")

print("rows in income file:", len(income_wide))
print("real countries:", len(countries))

income = to_long(income_wide, "gdp_pc")
credit = to_long(credit_wide, "credit_gdp")
print("income long rows, all entities:", len(income))

income = income[income["Country Code"].isin(countries)]
credit = credit[credit["Country Code"].isin(countries)]
print("income long rows, countries only:", len(income))
print("credit long rows, countries only:", len(credit))
print("income missing values:", income["gdp_pc"].isna().sum())
print("credit missing values:", credit["credit_gdp"].isna().sum())

panel = income.merge(credit[["Country Code", "year", "credit_gdp"]],
                     on=["Country Code", "year"], how="inner",
                     validate="one_to_one")
print("merged rows:", len(panel))
print("duplicate country-years:", panel.duplicated(["Country Code", "year"]).sum())
both = panel.dropna(subset=["gdp_pc", "credit_gdp"])
print("rows with both values:", len(both))
print("countries with both:", both["Country Code"].nunique())

DERIVED = ROOT / "data" / "derived"
DERIVED.mkdir(parents=True, exist_ok=True)
panel.to_csv(DERIVED / "panel_full.csv", index=False)
both.to_csv(DERIVED / "panel_sample.csv", index=False)

years_per_country = both.groupby("Country Code").size()
print(years_per_country.describe())
print("saved panel_full.csv rows:", len(panel))
print("saved panel_sample.csv rows:", len(both))

EXCLUDE = {"SYR"}
sample = both[~both["Country Code"].isin(EXCLUDE)]
print("rows dropped as implausible credit values:", len(both) - len(sample))
print("final sample rows:", len(sample))
print("final sample countries:", sample["Country Code"].nunique())
print(sample.nlargest(6, "credit_gdp")[["Country Name", "year", "credit_gdp"]])
sample.to_csv(DERIVED / "panel_sample.csv", index=False)
