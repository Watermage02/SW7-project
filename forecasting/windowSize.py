from pathlib import Path
import numpy as np
import pandas as pd
from adf_test import exponential_smoothing
from arima import forecast_arima
from evaluationmatrix import evaluationmetrix
from forecasting import FORECAST_COLUMNS, prepare_series
from model_orders import ALPHA, MODEL_ORDERS
from test_csv_forecasting import CSV_FILE

TRAINING_FRACTION = 0.8
WINDOW_SIZES = [50, 100, 250, 500, None]  # Adjust based on your row count (None = full training set)

def main():
    readings = pd.read_csv(Path(__file__).resolve().parent / CSV_FILE)
    data = pd.DataFrame({col: prepare_series(readings, col) for col in FORECAST_COLUMNS})

    training_count = int(len(data) * TRAINING_FRACTION)
    training = data.iloc[:training_count]
    test = data.iloc[training_count:]

    results = []
    for column in FORECAST_COLUMNS:
        order = MODEL_ORDERS[column]

        for window in WINDOW_SIZES:
            if window is not None and window > len(training):
                continue
            values = training[column] if window is None else training[column].tail(window)
            forecast = forecast_arima(
                values,
                (0,1,1),
                len(test),
                with_intercept=True,
            )

            mae = abs(test[column].to_numpy() - np.asarray(forecast)).mean()
            label = "all" if window is None else str(window)
            results.append({"column": column, "window": label, "order": str(order), "MAE": mae})
            print(f"{column} | window={label} | MAE: {mae:.2f}")

if __name__ == "__main__":
    main()
