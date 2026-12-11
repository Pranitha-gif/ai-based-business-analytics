"""Turn the analytics results into plain-language business insights."""


def generate_insights(kpis: dict, forecast, mape: float, segments, anomalies) -> list:
    out = []
    out.append(
        f"Total revenue is ${kpis['total_revenue']:,.0f} from {kpis['total_orders']:,} orders "
        f"and {kpis['unique_customers']:,} customers (avg order ${kpis['avg_order_value']:,.2f})."
    )
    g = kpis["last_month_growth_pct"]
    trend = "grew" if g >= 0 else "declined"
    out.append(f"Revenue {trend} {abs(g):.1f}% in the most recent month versus the month before.")
    out.append(f"'{kpis['top_category']}' is the top category and '{kpis['top_region']}' is the top region.")

    nxt = forecast.iloc[0]
    out.append(
        f"Forecast: next month's revenue is about ${nxt:,.0f}; the 6-month outlook totals ${forecast.sum():,.0f} "
        f"(validation error ~{mape:.1f}% MAPE)."
    )
    top = segments.iloc[0]
    out.append(
        f"The '{segments.index[0]}' segment has {int(top['customers'])} customers with avg spend "
        f"${top['avg_spend']:,.0f} - prioritise retention and loyalty offers for them."
    )
    if len(segments) > 1:
        low = segments.iloc[-1]
        out.append(
            f"The '{segments.index[-1]}' segment ({int(low['customers'])} customers, "
            f"last order ~{low['avg_recency_days']:.0f} days ago) is the best target for nurture and upsell campaigns."
        )
    if len(anomalies):
        d = anomalies.index[0].date()
        out.append(
            f"{len(anomalies)} unusual sales days detected; the largest was {d} "
            f"(${anomalies.iloc[0]['revenue']:,.0f}). Check for promotions, bulk orders or data errors."
        )
    return out
