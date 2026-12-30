import json
import pandas as pd
from deltalake import write_deltalake, DeltaTable
from pathlib import Path

root = Path(__file__).resolve().parent.parent
latest = sorted((root / "data" / "raw").glob("sec_aapl_*.json"))[-1]
print("reading", latest.name)
d = json.load(open(latest, encoding="utf-8"))
metrics = ["NetIncomeLoss", "Assets", "Liabilities"]

rows = []
for m in metrics:
    for rec in d["facts"]["us-gaap"][m]["units"]["USD"]:
        rec["metric"] = m
        rows.append(rec)

df = pd.DataFrame(rows)
print(df.shape)
print(df.head())

df = df.rename(columns={"start": "period_start", "end": "period_end",
                        "val": "value", "filed": "known_at"})
for col in ["period_start", "period_end", "known_at"]:
    df[col] = pd.to_datetime(df[col]).dt.date

df["company_id"] = d["cik"]
df["unit"] = "USD"
df["loaded_at"] = pd.Timestamp.now(tz="UTC")

table_path = str(root / "data" / "delta" / "facts")
write_deltalake(table_path, df, mode="overwrite")

table = DeltaTable(table_path)
print("version", table.version(), "rows", len(table.to_pandas()))