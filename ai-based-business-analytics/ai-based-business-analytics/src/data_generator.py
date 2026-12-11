"""Generate a synthetic retail sales dataset so the project runs out of the box."""
import numpy as np
import pandas as pd


def generate_sales_data(n_customers: int = 300, days: int = 730, seed: int = 42) -> pd.DataFrame:
    rng = np.random.default_rng(seed)
    start = pd.Timestamp("2023-01-01")
    categories = {
        "Electronics": (150, 600),
        "Clothing": (20, 120),
        "Home": (30, 250),
        "Sports": (25, 200),
        "Beauty": (10, 80),
    }
    regions = ["North", "South", "East", "West"]
    rows = []
    order_id = 1
    for day in range(days):
        date = start + pd.Timedelta(days=day)
        # weekly + yearly seasonality + slow growth trend
        season = 1 + 0.25 * np.sin(2 * np.pi * day / 365) + (0.15 if date.dayofweek >= 5 else 0)
        growth = 1 + day / 1000
        n_orders = rng.poisson(12 * season * growth)
        for _ in range(n_orders):
            cat = rng.choice(list(categories))
            lo, hi = categories[cat]
            qty = int(rng.integers(1, 5))
            price = round(float(rng.uniform(lo, hi)), 2)
            rows.append(
                {
                    "order_id": order_id,
                    "date": date,
                    "customer_id": f"C{int(rng.integers(1, n_customers + 1)):04d}",
                    "category": cat,
                    "region": rng.choice(regions),
                    "quantity": qty,
                    "unit_price": price,
                }
            )
            order_id += 1
    df = pd.DataFrame(rows)
    # inject a few demand spikes so anomaly detection has something to find
    spike_days = rng.choice(df["date"].unique(), size=4, replace=False)
    extra = []
    for d in spike_days:
        for _ in range(60):
            extra.append(
                {
                    "order_id": order_id,
                    "date": pd.Timestamp(d),
                    "customer_id": f"C{int(rng.integers(1, n_customers + 1)):04d}",
                    "category": "Electronics",
                    "region": rng.choice(regions),
                    "quantity": 3,
                    "unit_price": round(float(rng.uniform(300, 600)), 2),
                }
            )
            order_id += 1
    df = pd.concat([df, pd.DataFrame(extra)], ignore_index=True)
    return df.sort_values("date").reset_index(drop=True)


if __name__ == "__main__":
    out = generate_sales_data()
    out.to_csv("data/sales.csv", index=False)
    print(f"Saved {len(out)} rows to data/sales.csv")
