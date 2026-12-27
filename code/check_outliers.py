from pathlib import Path
import pandas as pd

ROOT = Path(__file__).resolve().parent.parent
df = pd.read_csv(ROOT / "data" / "derived" / "panel_sample.csv")

print(df.nlargest(12, "credit_gdp")[["Country Name", "year", "credit_gdp"]])

syria = df[df["Country Code"] == "SYR"][["year", "credit_gdp", "gdp_pc"]]
print(syria.to_string(index=False))
