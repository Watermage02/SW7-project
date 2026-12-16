from pathlib import Path
import numpy as np
import pandas as pd
from forecasting import FORECAST_COLUMNS, prepare_series
from arima import forecast_arima

CSV_FILE = "sensor_data_Classroom_1_1.csv"
TRAINING_FRACTION = 0.8
TRIM_MINUTES = 5
PQ_PAIRS = [(1, 0), (0, 1), (1, 1), (2, 2)]
DS = [0, 1, 2]

def trim_warmup(data, minutes):   # same as in your stationarity script
    if minutes <= 0:
        return data
    return data[data.index >= data.index[0] + pd.Timedelta(minutes=minutes)]

def main():
    readings = pd.read_csv(Path(__file__).resolve().parent / CSV_FILE)
    data = pd.DataFrame()
    for column in FORECAST_COLUMNS:
        data[column] = prepare_series(readings, column)
    data = trim_warmup(data, TRIM_MINUTES)

    n_train = int(len(data) * TRAINING_FRACTION)
    train, test = data.head(n_train), data.tail(len(data) - n_train)

    for column in FORECAST_COLUMNS:
        actual = test[column].to_numpy()
        rows = []
        for p, q in PQ_PAIRS:
            for d in DS:
                try:
                    fc = forecast_arima(train[column], (p, d, q), len(test),
                                        with_intercept=(d == 0))
                    mae = np.abs(actual - fc).mean()
                except Exception as e:
                    mae = np.nan
                    print(f"{column} {(p, d, q)} failed: {e}")
                rows.append({"pq": f"({p},{q})", "d": d, "MAE": mae})

        table = pd.DataFrame(rows).pivot(index="pq", columns="d", values="MAE")
        print(f"\n{column}: MAE by (p,q) and d")
        print(table.round(3).to_string())
        print(f"  baseline last value: {np.abs(actual - train[column].iloc[-1]).mean():.3f}")
        print(f"  baseline train mean: {np.abs(actual - train[column].mean()).mean():.3f}")

if __name__ == "__main__":
    main()