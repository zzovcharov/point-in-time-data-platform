import pandas as pd
import pathlib
from deltalake import DeltaTable

root = pathlib.Path(__file__).parent.parent
df = DeltaTable(str(root / "data" / "delta" / "facts")).to_pandas()

def as_of(df, date):
    known = df[df["known_at"] <= pd.to_datetime(date).date()]
    known = known.sort_values("known_at")
    keys = ["metric", "period_start", "period_end"]
    return known.groupby(keys).last().reset_index()

from datetime import date

for d in ["2009-12-31", "2010-02-01"]:
    r = as_of(df, d)
    hit = r[(r["metric"] == "NetIncomeLoss") & (r["period_end"] == date(2009, 9, 26)) & (r["period_start"] == date(2008, 9, 28))]
    print(d, hit["value"].tolist())