import ast
import matplotlib.pyplot as plt
import pandas as pd
from forecasting import FORECAST_COLUMNS
import numpy as np


def get_d(label):
    """Return d from an order label like (1, 1, 0) or '(1, 1, 0)'."""
    order = ast.literal_eval(label) if isinstance(label, str) else label
    return order[1]


def evaluationmetrix(results):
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

        # best cell for each d
        row_d = np.array([get_d(lbl) for lbl in matrix.index])
        best_cells = set()
        for d in sorted(set(row_d)):
            rows = np.where(row_d == d)[0]
            sub = data[rows, :]
            r, c = np.unravel_index(np.nanargmin(sub), sub.shape)
            best_row, best_col = rows[r], c
            best_cells.add((best_row, best_col))

            # blue frame around the best result for this d
            ax.add_patch(plt.Rectangle((best_col - 0.5, best_row - 0.5), 1, 1,
                                       fill=False, edgecolor="blue", linewidth=3))
            print(f"{column} | d={d} | best {matrix.index[best_row]}, "
                  f"alpha={matrix.columns[best_col]}, MAE={data[best_row, best_col]:.2f}")

        for r in range(data.shape[0]):
            for c in range(data.shape[1]):
                ax.text(c, r, f"{data[r, c]:.2f}", ha="center", va="center",
                        fontsize=8,
                        fontweight="bold" if (r, c) in best_cells else "normal")

        ax.set_title(f"{column}: best result for each d (blue frames)")
        fig.colorbar(image, ax=ax, label="MAE")
        fig.tight_layout()
        fig.savefig(f"matrix_{column}.png", dpi=150)

    plt.show()