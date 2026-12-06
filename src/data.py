"""Loaders for the project datasets (see data/README.md for provenance)."""

from __future__ import annotations

from pathlib import Path

import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "data"

# Main datasets (decided 2026-12-05, see docs/data_sources.md)
LINEAR_SOURCE_ID = "starbucks_uk_2026"
HEALY_FILE = "caffeine_pk_healy1991.csv"
HEALY_DOSE_MG = 200.0
HEALY_PUBLISHED_HALF_LIFE_H = (4.8, 1.1)  # mean, SD (Healy et al., 1991)


def load_caffeine_by_size(source_id: str = LINEAR_SOURCE_ID) -> pd.DataFrame:
    """Cup volume (ml) and caffeine (mg) rows for one source."""
    df = pd.read_csv(DATA / "caffeine_by_size.csv")
    out = df[df["source_id"] == source_id].copy()
    if out.empty:
        raise ValueError(f"no rows for source_id={source_id!r}; available: {sorted(df.source_id.unique())}")
    return out.sort_values("volume_ml").reset_index(drop=True)


def load_pk(filename: str = HEALY_FILE) -> pd.DataFrame:
    """Full concentration-time profile (absorption + elimination)."""
    return pd.read_csv(DATA / filename)


def elimination_phase(df: pd.DataFrame) -> pd.DataFrame:
    """Rows from the concentration peak onward, with time shifted so the peak is t = 0.

    Returns columns: time_h, time_since_peak_h, concentration.
    A for the exponential model is the concentration at the peak (first row).
    """
    df = df.sort_values("time_h").reset_index(drop=True)
    i_peak = int(df["concentration"].idxmax())
    out = df.loc[i_peak:, ["time_h", "concentration"]].copy()
    out.insert(1, "time_since_peak_h", out["time_h"] - df.loc[i_peak, "time_h"])
    return out.reset_index(drop=True)


def load_healy_elimination() -> pd.DataFrame:
    """Healy 1991 elimination phase (from data/healy1991_elimination.csv)."""
    return pd.read_csv(DATA / "healy1991_elimination.csv")
