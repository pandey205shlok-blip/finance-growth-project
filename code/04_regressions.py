from pathlib import Path
import numpy as np
import pandas as pd
import statsmodels.formula.api as smf

ROOT = Path(__file__).resolve().parent.parent
df = pd.read_csv(ROOT / "data" / "derived" / "panel_sample.csv")
df["ln_gdp_pc"] = np.log(df["gdp_pc"])

specs = {
    "(1) Pooled": "credit_gdp ~ ln_gdp_pc",
    "(2) Year FE": "credit_gdp ~ ln_gdp_pc + C(year)",
    "(3) Country + year FE": "credit_gdp ~ ln_gdp_pc + C(year) + C(Q('Country Code'))",
}

rows = []
for name, formula in specs.items():
    fit = smf.ols(formula, data=df).fit(
        cov_type="cluster", cov_kwds={"groups": df["Country Code"]})
    rows.append({"model": name,
                 "coef_ln_gdp_pc": round(fit.params["ln_gdp_pc"], 2),
                 "std_err": round(fit.bse["ln_gdp_pc"], 2),
                 "p_value": round(fit.pvalues["ln_gdp_pc"], 4),
                 "r_squared": round(fit.rsquared, 3),
                 "n_obs": int(fit.nobs),
                 "n_countries": df["Country Code"].nunique()})

table = pd.DataFrame(rows)
out = ROOT / "output" / "tables"
out.mkdir(parents=True, exist_ok=True)
table.to_csv(out / "table2_regressions.csv", index=False)
print(table.to_string(index=False))
