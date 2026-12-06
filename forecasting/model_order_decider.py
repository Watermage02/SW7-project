from pathlib import Path  
from pprint import pformat
from pmdarima.arima import auto_arima 
from forecasting import FORECAST_COLUMNS, prepare_series
from test_csv_forecasting import CSV_FILE, load_csv


def decide_order(series):  
    if len(series) < 30:  #requires at least 30 readings before searching. csven clasroom har cirka fx ca 1500 readings
        raise ValueError("At least 30 historical readings are required.")

    model = auto_arima(#Search for a fitted model using the settings below.
        series.to_numpy(), 
        start_p=0,  
        start_q=0,  
        max_p=8, 
        max_q=8,  
        max_d=0.1, #with max_d=0 it will only search for ARMA models
        seasonal=False,  
        with_intercept="auto",  
        information_criterion="aicc", #Rank the searched models using corrected AICc, so it chooses the model with lowest score.
        stepwise=True,  #Searchs nearby model orders step by step.
        trace=True,  #Prints the model scores and fitting times.
        suppress_warnings=True, 
        error_action="warn", 
        maxiter=200,  #Allow up to 200 fitting iterations. pmdarima default is 50. it can stop earlier if it converges before that.
    )  
    aicc = float(model.aicc())  #Reads the selected model''s corrected aic score
    return { 
        "settings": { 
            "order": tuple(int(value) for value in model.order),  # Storesthe selected p, d, q order as integers
            "with_intercept": bool(model.with_intercept),  #Stores the selected intercept choice as true or false
        },  
        "aicc": aicc,  
    }  


def main():
    measurements = load_csv(Path(__file__).resolve().parent / CSV_FILE)  #loads the csv file
    suggested = {}  
    print("Selecting orders and intercept settings using AICc.", flush=True) 
    for column in FORECAST_COLUMNS:  
        print(f"\nChecking {column}...", flush=True)  
        series = prepare_series(measurements, column) 
        result = decide_order(series) 
        suggested[column] = result["settings"]  
        print(f"  Selected settings: {result['settings']}", flush=True)  
        print(f"  AICc: {result['aicc']:.3f}", flush=True) 

    print("\nSuggested settings for forecasting/model_orders.py:", flush=True)  
    print("MODEL_ORDERS = " + pformat(suggested, sort_dicts=False), flush=True)  
    return suggested  


if __name__ == "__main__":  
    main()  
