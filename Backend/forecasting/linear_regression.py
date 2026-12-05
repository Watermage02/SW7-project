import pandas as pd 
from sklearn.linear_model import LinearRegression  #Import the linear regression model
from forecasting import FORECAST_COLUMNS, prepare_series    #Reusing the existing date sorting and gap handling


def forecast_linear_regression(measurements, minutes):  
    if minutes <= 0:  
        raise ValueError("Forecast minutes must be positive.")  
    data = pd.DataFrame()
    for column in FORECAST_COLUMNS:  # Prepare one sensor column at a time.
        data[column] = prepare_series(measurements, column)  #reusing the function from arima that just prepares/checks data.
    start_time = data.index[0]  #Measure elapsed time from the first reading
    seconds = (data.index - start_time).total_seconds()  #Convert the reading times to elapsed seconds. e.g if first reading was at 12:00:00 then that would become 0 elapsed seconds. 12:00:05 is 5 elapsed seconds etc.
    X = seconds.to_numpy().reshape(-1, 1)  #using elapsed seconds as the input. converts the time values into numerical arrays. 1 means one coloumn and -1 means the library will figure out how many rows automatically by seeing how many values are in the series.
    y = data.to_numpy()  #Use the three sensor columns as the outputs. converts the sensor columns into numerical arrays

    model = LinearRegression()  #Create one model with three outputs.
    model.fit(X, y)  #Fit CO2, temperature, humidity together

    forecast_time = data.index[-1] + pd.Timedelta(minutes=minutes)  #Find the requested future time. takes the latest reading ([-1]) and adds the requested minutes to it
    future_seconds = (forecast_time - start_time).total_seconds()  #Express that time in elapsed seconds. Remember our linear regression model works on elapsed seconds and not timestamps
    predictions = model.predict([[future_seconds]])[0]  #Predict all three values in one. [0] is used to get the first (and only) row of the prediction result. we need [0] regardless since the libary returns rows even when we request one time. 
    return { #returns the forecasting result
        "Computer_Time": forecast_time.isoformat(),  #Include the forecast time
        "Co2_ppm": float(predictions[0]),  
        "Temperature_C": float(predictions[1]), 
        "Humidity_percent": float(predictions[2]),  
    }  
