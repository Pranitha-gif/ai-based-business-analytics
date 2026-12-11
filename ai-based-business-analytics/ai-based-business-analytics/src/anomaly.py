"""Detect unusual daily revenue using Isolation Forest."""
import pandas as pd
from sklearn.ensemble import IsolationForest


def detect_anomalies(df: pd.DataFrame, contamination: float = 0.01, seed: int = 42) -> pd.DataFrame:
    daily = df.groupby("date").agg(revenue=("revenue", "sum"), orders=("order_id", "nunique"))
    model = IsolationForest(contamination=contamination, random_state=seed)
    daily["anomaly"] = model.fit_predict(daily[["revenue", "orders"]]) == -1
    return daily[daily["anomaly"]].sort_values("revenue", ascending=False)
