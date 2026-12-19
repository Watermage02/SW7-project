from pathlib import Path
import numpy as np
import pandas as pd
from arima import forecast_arima
from forecasting import FORECAST_COLUMNS, prepare_series
from test_csv_forecasting import CSV_FILE

TRAINING_FRACTION = 0.8
WINDOW_SIZES = [50, 100, 250, 500, 1000, None]  # None = full training set
TRIM_MINUTES = 5
ORDER = (1, 1, 0)  # (p, d, q)


def main():
    readings = pd.read_csv(Path(__file__).resolve().parent / CSV_FILE)
    data = pd.DataFrame({col: prepare_series(readings, col) for col in FORECAST_COLUMNS})
    data_trimmed = trim_warmup(data, TRIM_MINUTES)

    training_count = int(len(data_trimmed) * TRAINING_FRACTION)
    training = data_trimmed.iloc[:training_count]
    test = data_trimmed.iloc[training_count:]

    for column in FORECAST_COLUMNS:
        y_test = test[column].to_numpy()

        # --- Baseline ---
        mae_persist = np.abs(y_test - training[column].iloc[-1]).mean()
        print(f"{column} | baseline persistence | MAE: {mae_persist:.2f}")

        for window in WINDOW_SIZES:
            if window is not None and window > len(training):
                continue
            values = training[column] if window is None else training[column].tail(window)
            label = "all" if window is None else str(window)

            try:
                forecast = forecast_arima(
                    values,
                    ORDER,
                    len(test),
                    with_intercept=True,
                )
                mae = np.abs(y_test - np.asarray(forecast)).mean()
                print(f"{column} | window={label} | order={ORDER} | MAE: {mae:.2f}")
            except Exception as e:
                print(f"{column} | window={label} | order={ORDER} | FAILED: {e}")


def trim_warmup(data, minutes):
    if minutes <= 0:
        return data
    start = data.index[0] + pd.Timedelta(minutes=minutes)
    return data[data.index >= start]


if __name__ == "__main__":
    main()