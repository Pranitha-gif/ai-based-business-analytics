from src.data_generator import generate_sales_data
from src.forecasting import forecast_revenue
from src.kpis import compute_kpis, monthly_revenue
from src.preprocessing import clean_data
from src.segmentation import segment_customers


def _df():
    return clean_data(generate_sales_data(n_customers=60, days=400, seed=1))


def test_kpis():
    k = compute_kpis(_df())
    assert k["total_revenue"] > 0 and k["total_orders"] > 0


def test_forecast_length():
    fc, mape = forecast_revenue(monthly_revenue(_df()), horizon=4)
    assert len(fc) == 4 and mape >= 0


def test_segments():
    rfm, summary = segment_customers(_df(), n_clusters=3)
    assert summary["customers"].sum() == len(rfm)
