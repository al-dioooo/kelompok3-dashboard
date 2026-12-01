"""Load Online Retail II (UCI 502) once and cache it as a pickle.

Run from the project root:  .venv/bin/python -I scripts/load.py
"""
import sys
from pathlib import Path

import pandas as pd

ROOT = Path(__file__).resolve().parent.parent
RAW = ROOT / "data" / "raw" / "online_retail_II.xlsx"
CACHE = ROOT / "data" / "cache" / "combined.pkl"


def load() -> pd.DataFrame:
    if CACHE.exists():
        return pd.read_pickle(CACHE)
    sheets = pd.read_excel(RAW, sheet_name=None, dtype={"Invoice": str, "StockCode": str})
    df = pd.concat(sheets.values(), ignore_index=True)
    CACHE.parent.mkdir(parents=True, exist_ok=True)
    df.to_pickle(CACHE)
    return df


if __name__ == "__main__":
    df = load()
    print(df.shape)
    print(df.dtypes)
    print(df.head())
    sys.exit(0)
