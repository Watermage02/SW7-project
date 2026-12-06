# used as source for the code: https://apxml.com/courses/time-series-analysis-forecasting/chapter-2-decomposition-stationarity/statistical-stationarity-tests
# Import the adfuller function
from statsmodels.tsa.stattools import adfuller
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

# get the data from the csv file and get the Humidity_percent, Co2_ppm, and Temperature_C columns as pandas Series 
Humidity_percent = pd.read_csv('sensor_data_Classroom_1_1.csv', usecols=['Humidity_percent']).squeeze('columns')
Humidity = pd.Series(Humidity_percent)

Co2_ppm = pd.read_csv('sensor_data_Classroom_1_1.csv', usecols=['Co2_ppm']).squeeze('columns')
Co2 = pd.Series(Co2_ppm) 

Temperature_C = pd.read_csv('sensor_data_Classroom_1_1.csv', usecols=['Temperature_C']).squeeze('columns')
Temperature = pd.Series(Temperature_C) 


def exponential_smoothing(X, alpha):
    S = np.zeros(X.shape[0])
    S[0] = X[0]

    for t in range(1, X.shape[0]):
        S[t] = alpha * X[t - 1] + (1 - alpha) * S[t - 1]

    return S


# function for ADF test results
def perform_adf_test(series, series_name=""):
    print(f"--- ADF Test Results for {series_name} ---")
    # Perform the ADF test
    result = adfuller(series.dropna()) # dropna() handles potential NaNs from differencing

    # Extract and print results
    print(f'ADF Statistic: {result[0]:.4f}')
    print(f'p-value: {result[1]:.4f}')
    print('Critical Values:')
    for key, value in result[4].items():
        print(f'\t{key}: {value:.4f}')

    # Interpret the p-value
    if result[1] <= 0.05:
        print("\nData is likely stationary.")
    else:
        print("\nData is likely non-stationary.")
    print("-"*(30 + len(series_name))) # Separator
    return result[1]


alpha = 0.1 #this is the smoothing constant used for exponential smoothing! between 0 and 1, where a higher value gives more weight to recent observations

smoothed_co2 = pd.Series(exponential_smoothing(Co2.to_numpy(), alpha))
smoothed_temperature = pd.Series(exponential_smoothing(Temperature.to_numpy(), alpha))
smoothed_humidity = pd.Series(exponential_smoothing(Humidity.to_numpy(), alpha))



# Test Humidity data
#perform_adf_test(Humidity, "Humidity Percent")
# test Smoothed Humidity data
smoothed_humidity_p_value = perform_adf_test(smoothed_humidity, "Smoothed Humidity Percent")

print("\n") # Add space between outputs

# Test CO2 data
#perform_adf_test(Co2, "CO2 PPM")
# test Smoothed CO2 data
smoothed_co2_p_value = perform_adf_test(smoothed_co2, "Smoothed CO2 PPM")
print("\n") # Add space between outputs

# Test Temperature data
#perform_adf_test(Temperature, "Temperature")
# test Smoothed Temperature data
smoothed_temperature_p_value = perform_adf_test(smoothed_temperature, "Smoothed Temperature")


# Plot of the original and smoothed readings
variables = [
    (Co2, smoothed_co2, smoothed_co2_p_value, "CO₂", "CO₂ (ppm)"),
    (Temperature, smoothed_temperature, smoothed_temperature_p_value, "Temperature", "Temperature (°C)"),
    (Humidity, smoothed_humidity, smoothed_humidity_p_value, "Humidity", "Humidity (%)"),
]

fig, axes = plt.subplots(3, 1, figsize=(12, 10), sharex=True)

for ax, (original, smoothed, p_value, name, ylabel) in zip(axes, variables):
    ax.plot(original, label=f"Original {name}", linewidth=1)
    ax.plot(smoothed, label=f"Smoothed {name}", linewidth=1)
    ax.set_title(f"Original and smoothed {name} readings")
    ax.set_title(f"The p-value is {p_value:.4f}")
    ax.set_ylabel(ylabel)
    ax.legend()

axes[-1].set_xlabel("Reading number")
plt.tight_layout()
plt.show()
