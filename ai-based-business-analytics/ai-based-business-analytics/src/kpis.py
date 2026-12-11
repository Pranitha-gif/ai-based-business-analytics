"""Descriptive analytics: core business KPIs."""
import pandas as pd


def compute_kpis(df: pd.DataFrame) -> dict:
    monthly = df.groupby("month")["revenue"].sum()
    mom = monthly.pct_change().iloc[-1] * 100 if len(monthly) > 1 else float("nan")
    return {
        "total_revenue": float(df["revenue"].sum()),
        "total_orders": int(df["order_id"].nunique()),
        "unique_customers": int(df["customer_id"].nunique()),
        "avg_order_value": float(df["revenue"].mean()),
        "last_month_growth_pct": float(mom),
        "top_category": df.groupby("category")["revenue"].sum().idxmax(),
        "top_region": df.groupby("region")["revenue"].sum().idxmax(),
    }


def revenue_by(df: pd.DataFrame, column: str) -> pd.Series:
    return df.groupby(column)["revenue"].sum().sort_values(ascending=False)


def monthly_revenue(df: pd.DataFrame) -> pd.Series:
    return df.groupby("month")["revenue"].sum()
