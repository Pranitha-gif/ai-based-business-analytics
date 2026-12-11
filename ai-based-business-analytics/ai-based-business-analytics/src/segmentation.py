"""Customer segmentation with RFM features and K-Means."""
import pandas as pd
from sklearn.cluster import KMeans
from sklearn.preprocessing import StandardScaler


def rfm_table(df: pd.DataFrame) -> pd.DataFrame:
    snapshot = df["date"].max() + pd.Timedelta(days=1)
    return df.groupby("customer_id").agg(
        recency=("date", lambda s: (snapshot - s.max()).days),
        frequency=("order_id", "nunique"),
        monetary=("revenue", "sum"),
    )


def segment_customers(df: pd.DataFrame, n_clusters: int = 4, seed: int = 42):
    rfm = rfm_table(df)
    scaled = StandardScaler().fit_transform(rfm)
    km = KMeans(n_clusters=n_clusters, n_init=10, random_state=seed).fit(scaled)
    rfm["cluster"] = km.labels_

    # name segments by relative monetary value (highest = "High Value")
    order = rfm.groupby("cluster")["monetary"].mean().sort_values(ascending=False).index
    names = ["High Value", "Upper-Mid Value", "Lower-Mid Value", "Low Value", "Very Low Value", "Minimal Value"]
    mapping = {c: names[i] for i, c in enumerate(order)}
    rfm["segment"] = rfm["cluster"].map(mapping)
    summary = rfm.groupby("segment").agg(
        customers=("monetary", "size"),
        avg_recency_days=("recency", "mean"),
        avg_orders=("frequency", "mean"),
        avg_spend=("monetary", "mean"),
    ).sort_values("avg_spend", ascending=False)
    return rfm, summary
