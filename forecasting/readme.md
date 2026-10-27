# Classroom forecasting
Forecasts CO2, temperature and humidity using ARMA/ARIMA. For now we use
sensor_data_Classroom_1_1.csv. The database will be connected later

## Run the forecast
python -m pip install pmdarima
python test_csv_forecasting.py


Change FORECAST_MINUTES in test_csv_forecasting.py to chose how far ahead you wanna
to forecast. For example, 30 means 30 minutes after the latest CSV reading

The result is one json object with Computer_Time, Co2_ppm, Temperature_C
and Humidity_percent. 

## search model orders/structure, this will be done automatically using pmarima library to select the p, d and q parameters for os instead of manually trying each combination. its best model is the one with lowest AIC score.
run this file
python model_order_decider.py

Nothing is overwritten automatically.!! u have to write it yourself in the model_order.py file.