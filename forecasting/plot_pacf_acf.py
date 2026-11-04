from pathlib import Path
import matplotlib.pyplot as plt
import pandas as pd
from statsmodels.graphics.tsaplots import plot_acf, plot_pacf
from arima import prepare_series

CSV_FILE = Path(__file__).resolve().parent / "sensor_data_Group_Room_1_2.csv"
COLUMN = "Co2_ppm"
LAGS = 20
series = prepare_series(pd.read_csv(CSV_FILE), COLUMN)

fig, axes = plt.subplots(2, 1) #2 rows, 1 coloum (visually stacked)
plot_acf(series, lags=LAGS, ax=axes[0])
plot_pacf(series, lags=LAGS, ax=axes[1])
axes[0].set_xticks(range(LAGS + 1))
axes[1].set_xticks(range(LAGS + 1))
plt.tight_layout()
plt.show()