import pandas as pd 


FORECAST_COLUMNS = ("Co2", "Temperature", "Humidity")  #the three sensor columns to forecast.


def prepare_series(measurements, column):  #coloumn here is fx co2 or temperature or humidity
    df = pd.DataFrame(measurements)  
    if df.empty:  
        raise ValueError("No measurements were provided") 

    if not {"Time", column}.issubset(df.columns):  
        raise ValueError(f"Measurements must contain Time and {column}")  

    #cleaning data
    df["Time"] = pd.to_datetime(df["Time"])  #Convert the csv time strings into dates.
    df[column] = pd.to_numeric(df[column], errors="coerce")
    df = df.sort_values("Time")  #Put the oldest readings first and the newest last, just to be sure since they provided csv already are

    last_gap = df.loc[df["Time"].diff() > pd.Timedelta(seconds=10), "Time"].max()  #Find the reading after the latest long gap
    if pd.notna(last_gap):  #Keep all readings if there is no long gap.
        df = df[df["Time"] >= last_gap]  #Use only readings after that gap.

    return df.set_index("Time")[column]  #Return the original sensor values with time as the index.
