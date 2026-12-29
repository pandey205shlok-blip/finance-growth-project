from pathlib import Path

import pandas as pd

OUT = Path("output/tables")


def save_table(table, filename):
    table.to_html(OUT / filename, index=False, border=1)


summary = pd.read_csv(OUT / "table1_summary.csv", index_col=0)
summary.index = [
    {
        "gdp_pc": "GDP per capita (current US$)",
        "ln_gdp_pc": "Log GDP per capita",
        "credit_gdp": "Domestic credit to private sector (% of GDP)",
    }[name]
    for name in summary.index
]
summary = summary.rename(columns={
    "count": "N", "mean": "Mean", "std": "Std. dev.",
    "min": "Min", "50%": "Median", "max": "Max",
})
for column in summary.columns:
    fmt = ",.0f" if column == "N" else ",.2f"
    summary[column] = summary[column].map(lambda value: format(value, fmt))
save_table(summary.rename_axis("Variable").reset_index(), "table1_summary.html")

models = pd.read_csv(OUT / "table2_regressions.csv").set_index("model")
specifications = {
    "(1) Pooled": ("No", "No"),
    "(2) Year FE": ("No", "Yes"),
    "(3) Country + year FE": ("Yes", "Yes"),
}
results = pd.DataFrame({
    "Variable or model feature": [
        "Log GDP per capita",
        "Country-clustered standard error",
        "Country fixed effects",
        "Year fixed effects",
        "Observations",
        "Countries",
    ],
})
for name, (country_fe, year_fe) in specifications.items():
    row = models.loc[name]
    results[name] = [
        f"{row['coef_ln_gdp_pc']:.2f}",
        f"({row['std_err']:.2f})",
        country_fe,
        year_fe,
        f"{row['n_obs']:,.0f}",
        f"{row['n_countries']:,.0f}",
    ]
save_table(results, "table2_regressions.html")
