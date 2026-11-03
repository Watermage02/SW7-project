from pathlib import Path
import pandas as pd
from arima import forecast_arima, prepare_series
from model_orders import MODEL_ORDERS

CSV_FILE = Path(__file__).resolve().parent / "sensor_data_Classroom_1_1.csv"
TRAINING_FRACTION = 0.8  #first 80% are used for training and the 20% last for testing

def main():
    readings = pd.read_csv(CSV_FILE)

    for column, settings in MODEL_ORDERS.items():
        series = prepare_series(readings, column)
        training_count = int(len(series) * TRAINING_FRACTION)  #Number of readings used for training.
        training = series.head(training_count)  #Use the earliest 80% readings to fit the model
        test = series.tail(len(series) - training_count)  #Keep the latest readings for testing.
        actual = test.to_numpy()  #Actual sensor values to compare against
        predicted = forecast_arima(
            training,
            settings["order"],
            len(test),  #Predict one value per test reading
            with_intercept=settings["with_intercept"],
        )
        mae = abs(actual - predicted).mean()#average prediction error
        print(f"{column} MAE: {mae:.2f}")

if __name__ == "__main__":
    main()
