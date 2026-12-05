## Setup
Open a terminal in the project folder and run:

```powershell
cd forecasting
python -m pip install pandas numpy scikit-learn pmdarima matplotlib statsmodels
```

Run the commands below from the `forecasting` folder.

## Run a forecast

```powershell
python test_csv_forecasting.py
```

This script runs the selected model (selected in test_csv_forecasting.py file), converts its result from a Python dictionary to JSON-formatted text, and prints the text in the terminal. The result contains the forecast time and predicted CO₂, temperature and humidity.

At the top of `test_csv_forecasting.py`, you can change:

- `MODEL`: `"linear_regression"` or `"arima"`.
- `CSV_FILE`: `"sensor_data_Classroom_1_1.csv"` or `"sensor_data_Group_Room_1_2.csv"`.
- `FORECAST_MINUTES`: how many minutes ahead to predict.

The defaults are linear regression, the classroom file and 30 minutes.

## Evaluate a model

```powershell
python evaluation.py
```
The file uses the model and CSV file selected in `test_csv_forecasting.py`. It trains on the first 80% of the prepared readings and tests on the remaining 20%. It prints the mean absolute error (MAE) for each sensor value. For example, a CO₂ MAE of 10 means predictions are 10 ppm away from the actual readings on average. Lower MAE means the predictions were closer to the readings.

## Find ARIMA parameters

```powershell
python model_order_decider.py
```

This searches for ARIMA parameters using the selected CSV file and prints the suggested parameters and their AICc scores. AICc helps compare the models searched by the `auto_arima` function; a lower score is preferred. To use the suggestions, copy them into `model_orders.py` since the command does not save them automatically.

## Explore the data

```powershell
python adf_test.py
```

This prints stationarity test results for the smoothed classroom CO2, temperature and humidity readings. (remember it can also be changed into NON smoothed readings, just uncomment/change some lines) It also displays a graph of the original and smoothed CO2 readings. The graph can be changed in the script to show another sensor variable.

```powershell
python plot_pacf_acf.py
```

This displays ACF and PACF graphs, which can help when choosing ARIMA parameters. By default, it uses classroom CO₂ data. PACF can help choose p, and ACF can help choose q.

## Overall about what the files purpose are and what each file produces:

`test_csv_forecasting.py`: Loads the selected CSV and prints a forecast as JSON-formatted text. 
`evaluation.py`:  Prints test MAE for each sensor value. 
`model_order_decider.py`:  Prints suggested ARIMA settings and scores. 
`adf_test.py`:  Prints stationarity test results for the smoothed readings and shows a CO2 graph.
`plot_pacf_acf.py`:Shows ACF and PACF graphs. 
`forecasting.py`: Prepares readings and returns sensor values with their times.
`linear_regression.py`: Returns a forecast as a Python dictionary using linear regression.
`arima.py`: Returns predictions using ARIMA/ARMA. 
`model_orders.py`:Stores the ARIMA parameters used for predictions and evaluation. 

## More about `forecasting.py`

This file prepares the readings used by both forecasting models and evaluation. For each sensor value, it checks that the data and required columns are present, converts the times and values, and sorts the readings from oldest to newest. If there is a gap of more than 10 seconds between readings, it keeps only the readings after the latest gap. It returns a pandas Series containing the selected sensor values indexed by time.

## More about `arima.py`

For a forecast, this file trains a separate ARIMA/ARMA model for CO2, temperature and humidity using the parameters in `model_orders.py`. Each model needs at least 30 valid readings (currently set). The forecast assumes readings are five seconds apart, so one minute ahead means 12 prediction steps. It calculates the steps up to the requested time and returns the final prediction for each sensor together with that time.

The main functions are:

- `fit_arima`: trains one model on the past readings of one sensor and returns the trained model.
- `forecast_arima`:calls fit_arima to train a model, then uses it to predict a number of future readings for one sensor. It returns all of those predictions. The evaluation script uses them to compare each prediction with the actual reading and calculate the error.
- `forecast_measurements`: uses `forecast_arima` for all three sensors and returns a Python dictionary with one prediction per sensor at the requested future time, together with that time.




