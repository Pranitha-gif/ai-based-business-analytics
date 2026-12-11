"""Load and clean the sales data."""
import pandas as pd

REQUIRED = ["order_id", "date", "customer_id", "category", "region", "quantity", "unit_price"]


def load_data(path: str) -> pd.DataFrame:
    df = pd.read_csv(path, parse_dates=["date"])
    missing = [c for c in REQUIRED if c not in df.columns]
    if missing:
        raise ValueError(f"Missing required columns: {missing}")
    return clean_data(df)


def clean_data(df: pd.DataFrame) -> pd.DataFrame:
    df = df.drop_duplicates(subset="order_id").dropna(subset=REQUIRED).copy()
    df = df[(df["quantity"] > 0) & (df["unit_price"] > 0)]
    df["revenue"] = df["quantity"] * df["unit_price"]
    df["month"] = df["date"].dt.to_period("M").dt.to_timestamp()
    return df.reset_index(drop=True)
