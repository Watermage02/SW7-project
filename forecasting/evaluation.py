from pathlib import Path
import pandas as pd
import numpy as np
from arima import forecast_arima
from evaluationmatrix import evaluationmetrix
from model_orders import MODEL_ORDERS
from model_orders import ALPHA
from forecasting import FORECAST_COLUMNS, prepare_series
from sklearn.linear_model import LinearRegression  # Import the linear regression model
from test_csv_forecasting import MODEL, CSV_FILE #The selected model and csv which is configured in that file.
from adf_test import exponential_smoothing


TRAINING_FRACTION = 0.8  #first 80% are used for training and the 20% last for testing
WINDOW_SIZES = {
    "Co2_ppm": 500,
    "Temperature_C": 250,
    "Humidity_percent": 250,
}
TRIM_MINUTES = 5

def main():
    readings = pd.read_csv(Path(__file__).resolve().parent / CSV_FILE)
    
    data = pd.DataFrame()
    for column in FORECAST_COLUMNS:
        data[column] = prepare_series(readings, column)

    data = trim_warmup(data, TRIM_MINUTES)
    training_count = int(len(data) * TRAINING_FRACTION)  #Number of training readings.
    training = data.head(training_count)  #Use the earliest 80%.
    test = data.tail(len(data) - training_count)  #keep the rest testing.

    if MODEL == "linear_regression":
        start_time = training.index[0]
        train_seconds = (training.index - start_time).total_seconds()
        test_seconds = (test.index - start_time).total_seconds()

        X_train = train_seconds.to_numpy().reshape(-1, 1)
        X_test = test_seconds.to_numpy().reshape(-1, 1)

        model = LinearRegression()
        model.fit(X_train, training.to_numpy())  #Fit all three sensors together.
        predicted = pd.DataFrame(
            model.predict(X_test),  #Predict at every test timestamp.
            index=test.index,
            columns=FORECAST_COLUMNS,
        )
        print("Evaluation results for linear regression:")
        for column in FORECAST_COLUMNS:
            actual = test[column].to_numpy()
            mae = abs(actual - predicted[column].to_numpy()).mean()
            print(f"{column} MAE: {mae:.2f}")

    elif MODEL == "arima":
        predicted = pd.DataFrame(index=test.index)
        window = WINDOW_SIZES[column] 
        results = []  # Store results for evaluation matrix
        for column in FORECAST_COLUMNS:
            #settings = MODEL_ORDERS[column]
            best_mae = float("inf")
            for order in [
            (0, 0, 0), (0, 0, 1), (0, 0, 2),
            (1, 0, 0), (1, 0, 1), (1, 0, 2),
            (2, 0, 0), (2, 0, 1), (2, 0, 2),
            (0, 1, 0), (0, 1, 1), (0, 1, 2),
            (1, 1, 0), (1, 1, 1), (1, 1, 2),
            (2, 1, 0), (2, 1, 1), (2, 1, 2),
            (0, 2, 0), (0, 2, 1), (0, 2, 2),
            (1, 2, 0), (1, 2, 1), (1, 2, 2),
            (2, 2, 0), (2, 2, 1), (2, 2, 2)
            ]:  
                for alpha in [None, 0.1, 0.3, 0.5, 0.7, 0.9]:  # None means no smoothing
                    values = training[column].tail(window)
                    #values = training[column]

                    if alpha is not None:  # None means no smoothing
                        smoothed = exponential_smoothing(values.to_numpy(), alpha)
                        # keep the same index (timestamps) as the original column
                        values = pd.Series(smoothed, index=values.index, name=column)


                    forecast = forecast_arima(
                        values,
                        order,
                        len(test),  #Predict one value per test reading.
                        with_intercept=True and order[1] == 0,
                    )

                    mae = abs(test[column].to_numpy() - np.asarray(forecast)).mean()
                    results.append({"column": column, "order": str(order),
                                    "alpha": "none" if alpha is None else str(alpha),
                                    "MAE": mae})
                    print(f"{column} order={order} alpha={alpha} MAE: {mae:.2f}")

                    if mae < best_mae:  # keep the best forecast
                        best_mae, best_order, best_alpha = mae, order, alpha
                        predicted[column] = forecast

            print(f"BEST {column}: order={best_order} alpha={best_alpha}\n")        
        
        evaluationmetrix(results)  # Call the evaluationmetrix function to generate the evaluation matrix

    else:
        raise ValueError('MODEL must be arima or linear_regression')

def trim_warmup(data, minutes):
    if minutes <= 0:
        return data
    start = data.index[0] + pd.Timedelta(minutes=minutes)
    return data[data.index >= start]

if __name__ == "__main__":
    main()
