from src.as_of import as_of
import pandas as pd


def make_table():
    df = pd.DataFrame([
        {"metric": "NetIncomeLoss", "period_start": "2008-09-28", "period_end": "2009-09-26", "value": 5704000000, "known_at": "2009-10-27"},
        {"metric": "NetIncomeLoss", "period_start": "2008-09-28", "period_end": "2009-09-26", "value": 8235000000, "known_at": "2010-01-25"},
    ])
    df["known_at"] = pd.to_datetime(df["known_at"]).dt.date
    return df

def test_before_revision_gives_old_value():
    result = as_of(make_table(), "2009-12-31")
    assert result["value"].tolist() == [5704000000]


def test_after_revision_gives_new_value():
    result = as_of(make_table(), "2010-02-01")
    assert result["value"].tolist() == [8235000000]