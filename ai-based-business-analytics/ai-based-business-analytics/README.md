# AI-Based Business Analytics

A simple base project that applies machine learning to business sales data.

## What it does
| Step | Technique | File |
|------|-----------|------|
| Data prep | Cleaning, revenue/month features | `src/preprocessing.py` |
| Descriptive analytics | KPIs, revenue by category/region | `src/kpis.py` |
| Predictive analytics | Revenue forecast (trend + seasonality, Linear Regression) | `src/forecasting.py` |
| Customer segmentation | RFM + K-Means | `src/segmentation.py` |
| Anomaly detection | Isolation Forest on daily sales | `src/anomaly.py` |
| Insights | Plain-language findings report | `src/insights.py` |
| Charts | Matplotlib PNGs | `src/visualize.py` |

## Setup
```bash
pip install -r requirements.txt
python main.py
```
Sample data is generated automatically in `data/sales.csv` on first run.

## Use your own data
CSV with columns: `order_id, date, customer_id, category, region, quantity, unit_price`
```bash
python main.py --data path/to/your.csv --horizon 6 --clusters 4
```

## Outputs (`outputs/`)
`report.txt`, `forecast.csv`, `segment_summary.csv`, `anomalies.csv`, `revenue_forecast.png`,
`revenue_breakdown.png`, `customer_segments.png`

## Tests
```bash
pip install pytest && pytest
```

## Ideas to extend
Add churn prediction, a Streamlit dashboard, an LLM-written executive summary, or a database source.
