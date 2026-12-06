import matplotlib.pyplot as plt
import pandas as pd
from forecasting import FORECAST_COLUMNS
import numpy as np

def evaluationmetrix(results) :
    table = pd.DataFrame(results)   

    for column in FORECAST_COLUMNS:
        matrix = table[table["column"] == column].pivot_table(
            index="order", columns="alpha", values="MAE", sort=False)

        print(f"\nMAE matrix for {column}:")
        print(matrix.round(2).to_string())

        data = matrix.to_numpy()
        fig, ax = plt.subplots(figsize=(9, 11))
        image = ax.imshow(data, cmap="RdYlGn_r", aspect="auto")  # green = low MAE
        ax.set_xticks(range(len(matrix.columns)), matrix.columns)
        ax.set_yticks(range(len(matrix.index)), matrix.index)
        ax.set_xlabel("alpha")
        ax.set_ylabel("(p, d, q)")

        best_row, best_col = np.unravel_index(np.nanargmin(data), data.shape)
        for r in range(data.shape[0]):
            for c in range(data.shape[1]):
                is_best = (r, c) == (best_row, best_col)
                ax.text(c, r, f"{data[r, c]:.2f}", ha="center", va="center",
                        fontsize=8, fontweight="bold" if is_best else "normal")

        # blue frame around the best result
        ax.add_patch(plt.Rectangle((best_col - 0.5, best_row - 0.5), 1, 1,
                                fill=False, edgecolor="blue", linewidth=3))
        ax.set_title(f"{column}: best {matrix.index[best_row]}, "
                    f"alpha={matrix.columns[best_col]}, MAE={data[best_row, best_col]:.2f}")
        fig.colorbar(image, ax=ax, label="MAE")
        fig.tight_layout()
        fig.savefig(f"matrix_{column}.png", dpi=150)

    plt.show()