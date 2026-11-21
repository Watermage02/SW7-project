from pathlib import Path
import pandas as pd
from arima import forecast_arima
from model_orders import MODEL_ORDERS
from forecasting import FORECAST_COLUMNS, prepare_series
from sklearn.linear_model import LinearRegression  # Import the linear regression model
from test_csv_forecasting import MODEL, CSV_FILE #The selected model and csv which is configured in that file.


TRAINING_FRACTION = 0.8  #first 80% are used for training and the 20% last for testing

def main():
    readings = pd.read_csv(Path(__file__).resolve().parent / CSV_FILE)

    data = pd.DataFrame()
    for column in FORECAST_COLUMNS:
        data[column] = prepare_series(readings, column)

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
        

    elif MODEL == "arima":
        predicted = pd.DataFrame(index=test.index)
        for column in FORECAST_COLUMNS:
            settings = MODEL_ORDERS[column]
            predicted[column] = forecast_arima(
                training[column],
                settings["order"],
                len(test),  #Predict one value per test reading.
                with_intercept=settings["with_intercept"],
            )
        print("Evaluation results for ARIMA/ARMA:")

    else:
        raise ValueError('MODEL must be arima or linear_regression')

    for column in FORECAST_COLUMNS:
        actual = test[column].to_numpy()  #Actual sensor values to compare against
        mae = abs(actual - predicted[column].to_numpy()).mean()  
        print(f"{column} MAE: {mae:.2f}")


if __name__ == "__main__":
    main()
