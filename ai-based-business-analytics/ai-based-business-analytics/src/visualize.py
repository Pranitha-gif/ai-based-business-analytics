"""Save charts to the outputs folder."""
import os
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt


def plot_revenue_and_forecast(monthly, forecast, out_dir):
    fig, ax = plt.subplots(figsize=(9, 4))
    ax.plot(monthly.index, monthly.values, marker="o", label="Actual")
    ax.plot(forecast.index, forecast.values, marker="o", linestyle="--", label="Forecast")
    ax.set_title("Monthly Revenue and 6-Month Forecast")
    ax.set_ylabel("Revenue")
    ax.legend()
    fig.autofmt_xdate()
    fig.tight_layout()
    fig.savefig(os.path.join(out_dir, "revenue_forecast.png"), dpi=120)
    plt.close(fig)


def plot_category_region(by_category, by_region, out_dir):
    fig, axes = plt.subplots(1, 2, figsize=(10, 4))
    by_category.plot.bar(ax=axes[0], title="Revenue by Category")
    by_region.plot.bar(ax=axes[1], title="Revenue by Region", color="tab:orange")
    for ax in axes:
        ax.set_xlabel("")
        ax.tick_params(axis="x", rotation=30)
    fig.tight_layout()
    fig.savefig(os.path.join(out_dir, "revenue_breakdown.png"), dpi=120)
    plt.close(fig)


def plot_segments(rfm, out_dir):
    fig, ax = plt.subplots(figsize=(6, 5))
    for seg, grp in rfm.groupby("segment"):
        ax.scatter(grp["frequency"], grp["monetary"], label=seg, alpha=0.7)
    ax.set_xlabel("Orders (frequency)")
    ax.set_ylabel("Total spend (monetary)")
    ax.set_title("Customer Segments (RFM + K-Means)")
    ax.legend()
    fig.tight_layout()
    fig.savefig(os.path.join(out_dir, "customer_segments.png"), dpi=120)
    plt.close(fig)
