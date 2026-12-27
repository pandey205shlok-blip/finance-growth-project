from pathlib import Path
import numpy as np
import pandas as pd

ROOT = Path(__file__).resolve().parent.parent
df = pd.read_csv(ROOT / "data" / "derived" / "panel_sample.csv")
df["ln_gdp_pc"] = np.log(df["gdp_pc"])

cols = ["gdp_pc", "ln_gdp_pc", "credit_gdp"]
table = df[cols].describe().T[["count", "mean", "std", "min", "50%", "max"]].round(2)

out = ROOT / "output" / "tables"
out.mkdir(parents=True, exist_ok=True)
table.to_csv(out / "table1_summary.csv")
print(table)

top = df.loc[df["credit_gdp"].idxmax(), ["Country Name", "year", "credit_gdp"]]
low = df.loc[df["gdp_pc"].idxmin(), ["Country Name", "year", "gdp_pc"]]
print(top)
print(low)
