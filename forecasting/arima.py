from numbers import Integral 
import numpy as np  
import pandas as pd
from pmdarima.arima import ARIMA  #library for arma/arima model


def prepare_series(measurements, column):  #coloumn here is fx co2 or temperature or humidity
    df = pd.DataFrame(measurements)  
    if df.empty:  
        raise ValueError("No measurements were provided") 

    if not {"Computer_Time", column}.issubset(df.columns):  
        raise ValueError(f"Measurements must contain Computer_Time and {column}")  

    #cleaning data
    df["Computer_Time"] = pd.to_datetime(df["Computer_Time"])  #Convert the csv time strings into dates.
    df = df.sort_values("Computer_Time")  #Put the oldest readings first and the newest last, just to be sure since they provided csv already are

    last_gap = df.loc[df["Computer_Time"].diff() > pd.Timedelta(seconds=10), "Computer_Time"].max()  #Find the reading after the latest long gap
    if pd.notna(last_gap):  #Keep all readings if there is no long gap.
        df = df[df["Computer_Time"] >= last_gap]  #Use only readings after that gap.

    return df.set_index("Computer_Time")[column]  #Return the original sensor values with time as the index.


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
