from pathlib import Path
import numpy as np
import pandas as pd
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

ROOT = Path(__file__).resolve().parent.parent
df = pd.read_csv(ROOT / "data" / "derived" / "panel_sample.csv")
df["ln_gdp_pc"] = np.log(df["gdp_pc"])

TEAL, TERRA = "#1f7a7a", "#c4623f"
fig, ax = plt.subplots(1, 2, figsize=(11, 4.2))

ax[0].hist(df["credit_gdp"], bins=40, color=TEAL, edgecolor="white")
ax[0].set_xlabel("Private credit (% of GDP)")
ax[0].set_ylabel("Country-years")
ax[0].set_title("Distribution of private credit")

ax[1].scatter(df["ln_gdp_pc"], df["credit_gdp"], s=6, alpha=0.3, color=TEAL)
slope, intercept = np.polyfit(df["ln_gdp_pc"], df["credit_gdp"], 1)
xs = np.linspace(df["ln_gdp_pc"].min(), df["ln_gdp_pc"].max(), 100)
ax[1].plot(xs, intercept + slope * xs, color=TERRA, linewidth=2)
ax[1].set_xlabel("Log GDP per capita (current US$)")
ax[1].set_ylabel("Private credit (% of GDP)")
ax[1].set_title("Credit and income, 2000-2023")

fig.tight_layout()
out = ROOT / "output" / "figures"
out.mkdir(parents=True, exist_ok=True)
fig.savefig(out / "figure1_credit_income.png", dpi=200)
print("slope of line:", round(slope, 2))
print("correlation:", round(df["ln_gdp_pc"].corr(df["credit_gdp"]), 3))
