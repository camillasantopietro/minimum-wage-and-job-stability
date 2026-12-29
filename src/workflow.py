"""Shared paths and utilities for the empirical analysis notebooks."""

from pathlib import Path
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

ROOT = Path(__file__).resolve().parents[1]
BUILD = ROOT / "data" / "processed" / "reconstructed_v2"
TABLES = ROOT / "reports" / "tables"
FIGURES = ROOT / "reports" / "figures"
for path in (BUILD, TABLES, FIGURES):
    path.mkdir(parents=True, exist_ok=True)


def weighted_mean(x, w):
    valid = x.notna() & w.notna() & (w > 0) & np.isfinite(w)
    return np.average(x[valid], weights=w[valid]) if valid.any() else np.nan


def plot_style():
    plt.rcParams.update({"figure.figsize": (8.2, 4.2), "figure.dpi": 120,
        "font.size": 10, "axes.spines.top": False, "axes.spines.right": False,
        "axes.labelcolor":"#24354a", "axes.titleweight":"bold",
        "axes.grid":True, "axes.axisbelow":True, "grid.alpha":.18,
        "figure.facecolor":"white", "axes.facecolor":"white",
        "legend.frameon":False, "savefig.bbox":"tight"})


def finish(fig, filename):
    fig.tight_layout()
    fig.savefig(FIGURES / filename, dpi=180, bbox_inches="tight")
    return fig


def save_table(df, name):
    df.to_csv(TABLES/name,index=False)

