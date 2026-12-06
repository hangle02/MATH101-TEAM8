"""Shared figure style so every plot in the report/poster looks the same."""

from __future__ import annotations

from pathlib import Path

import matplotlib as mpl
import matplotlib.pyplot as plt

FIGURES = Path(__file__).resolve().parents[1] / "figures"

# Colour-blind-friendly palette (Okabe-Ito)
COLORS = ["#0072B2", "#E69F00", "#009E73", "#D55E00", "#CC79A7", "#56B4E9", "#F0E442", "#000000"]
DATA_COLOR = "#333333"
FIT_COLOR = "#D55E00"


def apply_style() -> None:
    mpl.rcParams.update({
        "figure.figsize": (7, 4.2),
        "figure.dpi": 110,
        "savefig.dpi": 200,
        "savefig.bbox": "tight",
        "axes.grid": True,
        "grid.alpha": 0.3,
        "axes.spines.top": False,
        "axes.spines.right": False,
        "axes.prop_cycle": mpl.cycler(color=COLORS),
        "font.size": 11,
        "axes.titlesize": 12,
        "legend.frameon": False,
        "lines.linewidth": 2,
    })


def save(fig: plt.Figure, name: str) -> Path:
    """Save to figures/<name>.png (axes must already carry units in their labels)."""
    FIGURES.mkdir(exist_ok=True)
    path = FIGURES / f"{name}.png"
    fig.savefig(path)
    return path
