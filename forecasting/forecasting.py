import pandas as pd 
from arima import forecast_arima, minutes_to_steps, prepare_series


FORECAST_COLUMNS = ("Co2_ppm", "Temperature_C", "Humidity_percent")  #the three sensor columns to forecast.


def forecast_measurements(measurements, model_orders, minutes):  #return one forecast containing all three sensor values.
    steps = minutes_to_steps(minutes)  
    series = {  #Stores a prepared time series for each column and is necessary because normal ARIMA works on one variable at a time
        column: prepare_series(measurements, column)  
        for column in FORECAST_COLUMNS
    } 
    latest_timestamp = series["Co2_ppm"].index[-1]  #Use the latest CO2 reading time as the starting time.
    if any(values.index[-1] != latest_timestamp for values in series.values()):  
        raise ValueError("Sensor histories must end at the same timestamp.")  

    target_timestamp = latest_timestamp + pd.Timedelta(minutes=minutes)  #ading the requested duration to the latest reading time.
    result = {"Computer_Time": target_timestamp.isoformat()}  #Start the result with the forecast time as text.

    for column in FORECAST_COLUMNS:  #forecasts each sensor separately.
        settings = model_orders.get(column)
        if settings is None:  
            raise ValueError(f"No ARIMA order has been selected for {column}.")  

        predictions = forecast_arima(  
            series[column],  
            settings["order"], 
            steps,  #ccalculate enough steps to reach the requested time
            with_intercept=settings["with_intercept"], 
        )  
        result[column] = float(predictions[-1])  #here we only keep the the last prediction of the list at its requested final time.
    return result 
