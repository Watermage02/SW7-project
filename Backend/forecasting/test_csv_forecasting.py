import json
from pathlib import Path  
import pandas as pd
from arima import forecast_measurements  
from linear_regression import forecast_linear_regression  # Import the alternative forecast function.
from model_orders import MODEL_ORDERS 


MODEL = "linear_regression"  # Choose "arima" or "linear_regression".
CSV_FILE = "sensor_data_Classroom_1_1.csv" #"sensor_data_Group_Room_1_2.csv" OR "sensor_data_Classroom_1_1.csv" 
FORECAST_MINUTES = 30  #Forecast this many minutes after the latest reading. 30 minutes is an example


def load_csv(file_path): 
    df = pd.read_csv(file_path)  
    required = {"Computer_Time", "Co2_ppm", "Temperature_C", "Humidity_percent"}  
    if not required.issubset(df.columns):  #checks if all coloumns exists
        raise ValueError(f"{file_path} does not contain all required sensor columns.")
    return df.to_dict(orient="records") 


def main():  #Simulates a forecast request using the csv readings.
    folder = Path(__file__).resolve().parent  
    measurements = load_csv(folder / CSV_FILE)   
    if MODEL == "arima":  
        forecast = forecast_measurements(measurements, MODEL_ORDERS, minutes=FORECAST_MINUTES) 
    elif MODEL == "linear_regression":  
        forecast = forecast_linear_regression(measurements, minutes=FORECAST_MINUTES)
    else:  
        raise ValueError('MODEL must be "arima" or "linear_regression".')
    print(json.dumps(forecast, indent=2))   


if __name__ == "__main__":   
    main()  
