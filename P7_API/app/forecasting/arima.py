from numbers import Integral 
import pandas as pd
from app.forecasting.forecasting import FORECAST_COLUMNS, prepare_series
import numpy as np  
from pmdarima.arima import ARIMA  #library for arma/arima model


def fit_arima(series, order, with_intercept=True):  #Fit the saved model order and intercept choice to the readings.
    if len(series) < 30:  #Require at least 30 readings before fitting since 30 is like 2.5 minutes of data with 5 second intervals
        raise ValueError("At least 30 training readings are required") 
    if not np.isfinite(series.to_numpy()).all():  
        raise ValueError("Training readings must be finite numbers")  

    model = ARIMA( 
        order=order, #(p, d, q)
        with_intercept=with_intercept,  #include or exclude a constant
        maxiter=200,  #Allow up to 200 fitting iterations.
    )  
    model.fit(series.to_numpy()) #this trains on the historical readings. then on line
    return model  #eturns the fitted model


def forecast_arima(series, order, steps, with_intercept=True):  #Forecast a given number  using the fitted model
    if isinstance(steps, bool) or not isinstance(steps, Integral) or steps <= 0:  #Require a positive whole number. so it rejects fx bools and negative numbers etc
        raise ValueError("Forecast steps must be a positive integer") 
    model = fit_arima(series, order, with_intercept)  
    predictions = np.asarray(model.predict(n_periods=int(steps)), dtype=float)  #generate future values as a numerical array
    if predictions.shape != (steps,) or not np.isfinite(predictions).all():  #Check the number and validity of predictions.
        raise ValueError("The model returned invalid forecast values") 
    return predictions  #Return all calculated forecast steps fro example 12-12:30 is 360 steps (5 second intervals)


def minutes_to_steps(minutes):  #im assuming the users requests a forecasts in minutes? This converts minutes to steps using the csv usual five second interval.
    if isinstance(minutes, bool) or not isinstance(minutes, Integral) or minutes <= 0:  
        raise ValueError("Forecast minutes must be a positive integer")  
    return int(minutes) * 12  #Assume twelve readings per minute, matching the csv usual interval, 5 seconds


def forecast_measurements(measurements, model_orders, minutes):  #return one forecast containing all three sensor values.
    steps = minutes_to_steps(minutes)  
    series = {  #Stores a prepared time series for each column and is necessary because normal ARIMA works on one variable at a time
        column: prepare_series(measurements, column)  
        for column in FORECAST_COLUMNS
    } 
    latest_timestamp = series["Co2"].index[-1]  #Use the latest CO2 reading time as the starting time.
    if any(values.index[-1] != latest_timestamp for values in series.values()):  
        raise ValueError("Sensor histories must end at the same timestamp.")  

    target_timestamp = latest_timestamp + pd.Timedelta(minutes=minutes)  #ading the requested duration to the latest reading time.
    result = {"Time": target_timestamp.isoformat()}  #Start the result with the forecast time as text.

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
