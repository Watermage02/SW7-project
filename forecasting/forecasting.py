import pandas as pd 


FORECAST_COLUMNS = ("Co2_ppm", "Temperature_C", "Humidity_percent")  #its role is to give the rest of the code one shared list of column names


def prepare_series(measurements, column):  #this function prepares the measurment data for each specific sensor variable. measurement is all historical data. coloumn here is fx co2 or temperature or humidity
    df = pd.DataFrame(measurements)  
    if df.empty:  
        raise ValueError("No measurements were provided") 

    if not {"Computer_Time", column}.issubset(df.columns):  
        raise ValueError(f"Measurements must contain Computer_Time and {column}")  

    #convert data types, sort measurements and handle time gaps
    df["Computer_Time"] = pd.to_datetime(df["Computer_Time"])  #Convert the csv time strings into dates.
    df[column] = pd.to_numeric(df[column], errors="coerce")  #Ensure sensor values are numeric
    df = df.sort_values("Computer_Time")  #Put the oldest readings first and the newest last, just to be sure since they provided csv already are

    last_gap = df.loc[df["Computer_Time"].diff() > pd.Timedelta(seconds=10), "Computer_Time"].max()  #Find the reading after the latest long gap
    if pd.notna(last_gap):  #Keep all readings if there is no long gap.
        df = df[df["Computer_Time"] >= last_gap]  #Use only readings after that gap.

    return df.set_index("Computer_Time")[column]  #Return the original sensor values with time as the index.
