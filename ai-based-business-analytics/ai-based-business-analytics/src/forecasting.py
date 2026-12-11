"""Predictive analytics: monthly revenue forecast using a simple ML model."""
import numpy as np
import pandas as pd
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_absolute_percentage_error


def _features(index: pd.DatetimeIndex, t0: pd.Timestamp) -> np.ndarray:
    t = ((index.year - t0.year) * 12 + (index.month - t0.month)).to_numpy()
    month = index.month.to_numpy()
    return np.column_stack([t, np.sin(2 * np.pi * month / 12), np.cos(2 * np.pi * month / 12)])


def forecast_revenue(monthly: pd.Series, horizon: int = 6):
    """Fit trend + yearly seasonality, hold out last 3 months for validation.

    Returns (forecast_series, mape_percent).
    """
    monthly = monthly.sort_index()
    t0 = monthly.index[0]
    X = _features(monthly.index, t0)
    y = monthly.values

    mape = float("nan")
    if len(monthly) > 6:
        model = LinearRegression().fit(X[:-3], y[:-3])
        mape = float(mean_absolute_percentage_error(y[-3:], model.predict(X[-3:])) * 100)

    model = LinearRegression().fit(X, y)
    future_idx = pd.date_range(monthly.index[-1] + pd.offsets.MonthBegin(1), periods=horizon, freq="MS")
    preds = model.predict(_features(future_idx, t0))
    return pd.Series(preds, index=future_idx, name="forecast"), mape
