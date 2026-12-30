import pandas as pd
import pathlib
from deltalake import DeltaTable


def as_of(df, date):
    known = df[df["known_at"] <= pd.to_datetime(date).date()]
    known = known.sort_values("known_at")
    keys = ["metric", "period_start", "period_end"]
    return known.drop_duplicates(keys, keep="last")

if __name__ == "__main__":
    root = pathlib.Path(__file__).parent.parent
    df = DeltaTable(str(root / "data" / "delta" / "facts")).to_pandas()
    for d in ["2009-12-31", "2010-02-01"]:
        r = as_of(df, d)
        print(d, r.shape)