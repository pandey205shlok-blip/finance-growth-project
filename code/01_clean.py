from pathlib import Path
import pandas as pd

ROOT = Path(__file__).resolve().parent.parent
RAW = ROOT / "data" / "raw"

def read_wb(folder, prefix):
    path = next((RAW / folder).glob(prefix + "*.csv"))
    df = pd.read_csv(path, skiprows=4)
    df = df.loc[:, ~df.columns.str.startswith("Unnamed")]
    return df

income = read_wb("income", "API_NY.GDP.PCAP.CD")
credit = read_wb("credit", "API_FS.AST.PRVT.GD.ZS")

print("income rows, columns:", income.shape)
print("credit rows, columns:", credit.shape)
print(income.iloc[:3, :6])
