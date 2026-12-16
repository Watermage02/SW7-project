from forecasting import FORECAST_COLUMNS, prepare_series 
from pathlib import Path  
import pandas as pd
import numpy as np
from statsmodels.tsa.stattools import adfuller, kpss
from pmdarima.arima import ndiffs
import matplotlib.pyplot as plt
from statsmodels.graphics.tsaplots import plot_acf, plot_pacf

CSV_FILE = "sensor_data_Classroom_1_1.csv"
TRAINING_FRACTION = 0.8
TRIM_MINUTES = 5  

def load_csv(file_path): #same as test_csv_forecasting
    df = pd.read_csv(file_path)  
    required = {"Computer_Time", "Co2_ppm", "Temperature_C", "Humidity_percent"}  
    if not required.issubset(df.columns):  #checks if all coloumns exists
        raise ValueError(f"{file_path} does not contain all required sensor columns.")
    return df.to_dict(orient="records") 

def exponential_smoothing(X, alpha): #same as adf_testing
    S = np.zeros(X.shape[0])
    S[0] = X[0]

    for t in range(1, X.shape[0]):
        S[t] = alpha * X[t - 1] + (1 - alpha) * S[t - 1]

    return S

def make_versions(series): #do d=0, 1, 2
    return {
        0: series,
        1: series.diff().dropna(),
        2: series.diff().diff().dropna(),
    }

def test_versions(series, column, alpha):
    rows = []
    versions = {0: series, 1: series.diff().dropna(), 2: series.diff().diff().dropna()}
    for d, s in versions.items():
        adf_p = adfuller(s, autolag="AIC")[1]
        kpss_p = kpss(s, regression="c", nlags="auto")[1]
        rows.append({"column": column, "alpha": alpha, "d": d,
                     "ADF_p": adf_p, "KPSS_p": kpss_p,
                     "stationary": adf_p < 0.05 and kpss_p > 0.05})
    return rows

def plot_stationarity(series, name, lags=30, tag=""):
    diff1 = series.diff().dropna()

    fig, axes = plt.subplots(2, 2, figsize=(14, 8))

    # top left: raw level (d=0)
    axes[0, 0].plot(series, linewidth=1)
    axes[0, 0].set_title(f"{name}: raw series (d=0)")

    # top right: first difference (d=1), with its mean as a reference line
    axes[0, 1].plot(diff1, linewidth=1)
    axes[0, 1].axhline(diff1.mean(), color="red", linestyle="--", label="mean")
    axes[0, 1].set_title(f"{name}: first difference (d=1)")
    axes[0, 1].legend()

    # bottom: ACF / PACF of the differenced series
    plot_acf(diff1, lags=lags, ax=axes[1, 0])
    axes[1, 0].set_title(f"{name}: ACF of d=1")
    plot_pacf(diff1, lags=lags, ax=axes[1, 1])
    axes[1, 1].set_title(f"{name}: PACF of d=1")

    fig.tight_layout()
    fig.savefig(f"stationarity_{name}{tag}.png", dpi=150)

    # quick over-differencing check
    print(f"{name}: lag-1 autocorrelation of d=1 series = {diff1.autocorr(lag=1):.3f}")

TRIM_MINUTES = 5  

def trim_warmup(data, minutes):
    if minutes <= 0:
        return data
    start = data.index[0] + pd.Timedelta(minutes=minutes)
    return data[data.index >= start]

def main():  

    #load data and split into train and test, we trim a bit to avoid incorrect data
    folder = Path(__file__).resolve().parent  
    measurements = load_csv(folder / CSV_FILE)   
    data = pd.DataFrame()
    for column in FORECAST_COLUMNS:
        data[column] = prepare_series(measurements, column)

    data = trim_warmup(data, TRIM_MINUTES)
    print(f"After trimming {TRIM_MINUTES} min: {len(data)} readings, starts at {data.index[0]}")

    training_count = int(len(data) * TRAINING_FRACTION)
    training = data.head(training_count)  
    test = data.tail(len(data) - training_count)  

    # split into columns
    Humidity_train = training["Humidity_percent"]
    Co2_train = training["Co2_ppm"]
    Temperature_train = training["Temperature_C"]

    Humidity_test = test["Humidity_percent"]
    Co2_test = test["Co2_ppm"]
    Temperature_test = test["Temperature_C"]

    # smooth for different alpha values

    alphas = [0.1, 0.3, 0.6, 0.9]
    series_map = {
        "co2": Co2_train,
        "temperature": Temperature_train,
        "humidity": Humidity_train,
    }

    smoothed = {
        alpha: {
            name: pd.Series(exponential_smoothing(s.to_numpy(), alpha), index=s.index)
            for name, s in series_map.items()
        }
        for alpha in alphas
    }

    all_series = {None: series_map}
    all_series.update(smoothed)


    rows = []
    for alpha, columns in all_series.items():
        for name, series in columns.items():
            rows += test_versions(series, name, alpha)

    results = pd.DataFrame(rows)
    results["alpha"] = results["alpha"].fillna("none") 
    print(results.to_string())

    for name, s in series_map.items():
        print(name, "ADF:", ndiffs(s, test="adf"), "KPSS:", ndiffs(s, test="kpss"))

    for name, s in series_map.items():
        plot_stationarity(s, name, tag=f"_trim{TRIM_MINUTES}")

    plt.show()


if __name__ == "__main__":   
    main()  

