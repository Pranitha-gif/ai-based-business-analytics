"""AI-Based Business Analytics - run the full pipeline.

Usage:
    python main.py                       # generates sample data if data/sales.csv is missing
    python main.py --data my_sales.csv   # use your own CSV
"""
import argparse
import os

from src.anomaly import detect_anomalies
from src.data_generator import generate_sales_data
from src.forecasting import forecast_revenue
from src.insights import generate_insights
from src.kpis import compute_kpis, monthly_revenue, revenue_by
from src.preprocessing import load_data
from src.segmentation import segment_customers
from src.visualize import plot_category_region, plot_revenue_and_forecast, plot_segments


def main():
    parser = argparse.ArgumentParser(description="AI-Based Business Analytics")
    parser.add_argument("--data", default="data/sales.csv", help="Path to sales CSV")
    parser.add_argument("--out", default="outputs", help="Output folder")
    parser.add_argument("--horizon", type=int, default=6, help="Forecast months")
    parser.add_argument("--clusters", type=int, default=4, help="Customer segments")
    args = parser.parse_args()

    os.makedirs(args.out, exist_ok=True)
    if not os.path.exists(args.data):
        os.makedirs(os.path.dirname(args.data) or ".", exist_ok=True)
        generate_sales_data().to_csv(args.data, index=False)
        print(f"Generated sample data at {args.data}")

    df = load_data(args.data)
    kpis = compute_kpis(df)
    monthly = monthly_revenue(df)
    forecast, mape = forecast_revenue(monthly, args.horizon)
    rfm, segments = segment_customers(df, args.clusters)
    anomalies = detect_anomalies(df)

    plot_revenue_and_forecast(monthly, forecast, args.out)
    plot_category_region(revenue_by(df, "category"), revenue_by(df, "region"), args.out)
    plot_segments(rfm, args.out)

    segments.round(1).to_csv(os.path.join(args.out, "segment_summary.csv"))
    forecast.round(2).to_csv(os.path.join(args.out, "forecast.csv"), header=True)
    anomalies.to_csv(os.path.join(args.out, "anomalies.csv"))

    insights = generate_insights(kpis, forecast, mape, segments, anomalies)
    report = "AI-BASED BUSINESS ANALYTICS REPORT\n" + "=" * 36 + "\n\n"
    report += "\n".join(f"{i}. {t}" for i, t in enumerate(insights, 1))
    with open(os.path.join(args.out, "report.txt"), "w") as f:
        f.write(report + "\n")

    print(report)
    print(f"\nCharts and CSVs saved in '{args.out}/'")


if __name__ == "__main__":
    main()
