# Finance and growth

## Overview

This project asks how GDP per capita is related to domestic credit to the private sector across countries, 2000-2023. It takes two World Bank series, cleans and merges them into a country-year panel, and describes the data with a summary table and a figure. It then estimates three regressions of credit (% of GDP) on log GDP per capita: pooled, with year fixed effects, and with country and year fixed effects. Standard errors are clustered by country. The results are associations, not causal effects.

## Requirements

- Python 3.9.6 (macOS). No proprietary software is needed.
- All packages and exact versions are listed in `requirements.txt` (pandas, numpy, matplotlib, statsmodels, scipy and their dependencies).
- Set-up from the repository root:

    python -m venv .venv
    source .venv/bin/activate
    pip install -r requirements.txt

## Data

Both series come from the World Bank World Development Indicators (WDI). The raw CSV files are unchanged and stored in the repository. Each CSV has 4 metadata lines before the header, so the code reads it with `skiprows=4`. The data were downloaded in December 2026, and the World Bank file states it was last updated on 2026-12-16.

| Variable | Series code | Link | Stored in |
|---|---|---|---|
| GDP per capita (current US$) | NY.GDP.PCAP.CD | https://data.worldbank.org/indicator/NY.GDP.PCAP.CD | data/raw/income/ |
| Domestic credit to private sector (% of GDP) | FS.AST.PRVT.GD.ZS | https://data.worldbank.org/indicator/FS.AST.PRVT.GD.ZS | data/raw/credit/ |

Each raw folder also holds the World Bank metadata files, which are used to separate countries from regional aggregates (such as "World" or "High income").

Derived data are written to `data/derived/` (`panel_full.csv` and `panel_sample.csv`).

### Sample construction

- 266 entities in the raw files, of which 217 are countries (aggregates are dropped using the metadata).
- Years 2000-2023, giving 5,208 country-year rows.
- 3,867 rows have both variables observed (186 countries).
- Syria (SYR) is excluded. It has 12 extreme credit values (846.9% to 2,193.6% of GDP, 2000-2011), which look like data problems. The final sample has 3,855 rows from 185 countries. `data/derived/panel_full.csv` keeps Syria. `data/derived/panel_sample.csv` is the analysis sample.

## How to run

From the repository root, after the set-up in Requirements, run:

    python run_all.py

This runs scripts `01` to `04` in `code/` in order. Runtime is under 1 minute (about 6 seconds) on a MacBook Air. No paths need changing, because all paths are relative to the repository root. The code has no random steps, so no seed is needed.

## Output map

| Output | Script | File |
|---|---|---|
| Table 1: summary statistics | code/02_summary.py | output/tables/table1_summary.csv |
| Figure 1: credit and income | code/03_figures.py | output/figures/figure1_credit_income.png |
| Table 2: regressions | code/04_regressions.py | output/tables/table2_regressions.csv |

Other scripts: `code/01_clean.py` builds the panels in `data/derived/`. `code/check_outliers.py` is a diagnostic check, and `run_all.py` runs the pipeline.

## Use of AI tools

I used an AI assistant (Perplexity) while working on this project. I used it to plan the project structure, explain methods and Git commands, help debug errors, and help draft code and documentation. I have read and run all submitted code, and I am responsible for it.
