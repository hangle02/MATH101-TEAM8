"""Component 1.4 helpers: which minimum does gradient descent reach?

Used by notebooks/02_local_minima.ipynb with the two-minima loss
tilted double-well loss L(a) = (a^2 - 1)^2 + a/2 + 1 from src/models.py (double_well_*).
"""

from __future__ import annotations

from dataclasses import dataclass
from typing import Callable, Optional, Sequence

import numpy as np

from src.gd import GDResult, gradient_descent

# Outcome labels for one run
GLOBAL, LOCAL, MAXIMUM, NO_CONVERGENCE, DIVERGED = "global", "local", "max", "none", "diverged"


def classify(res: GDResult, global_min: float, local_min: float,
             local_max: Optional[float] = None, atol: float = 1e-3) -> str:
    """Label where a run ended: global / local minimum, the maximum, no convergence, diverged."""
    if res.diverged:
        return DIVERGED
    if not res.converged:
        return NO_CONVERGENCE
    a = res.a_final
    if abs(a - global_min) < atol:
        return GLOBAL
    if abs(a - local_min) < atol:
        return LOCAL
    if local_max is not None and abs(a - local_max) < atol:
        return MAXIMUM
    return NO_CONVERGENCE


def basin_map(dL: Callable[[float], float], a0s: Sequence[float], eta: float,
              global_min: float, local_min: float, local_max: Optional[float] = None,
              L: Optional[Callable[[float], float]] = None,
              max_iter: int = 5000, tol: float = 1e-8) -> np.ndarray:
    """Outcome label for every starting value in a0s (same eta for all)."""
    out = []
    for a0 in a0s:
        res = gradient_descent(dL, float(a0), eta, L, max_iter=max_iter, tol=tol)
        out.append(classify(res, global_min, local_min, local_max))
    return np.array(out)


@dataclass
class RestartResult:
    starts: np.ndarray        # the K random starting values
    finals: np.ndarray        # a_final of each run
    losses: np.ndarray        # L(a_final) of each run (inf if the run did not converge)
    best_a: float
    best_loss: float


def random_restart(dL: Callable[[float], float], L: Callable[[float], float], eta: float,
                   k: int, low: float, high: float,
                   rng: Optional[np.random.Generator] = None,
                   max_iter: int = 5000, tol: float = 1e-8) -> RestartResult:
    """Run gradient descent from k uniform random starts in [low, high]; keep the lowest loss.

    Runs that do not converge are ignored when choosing the best (their loss is set to inf).
    """
    rng = np.random.default_rng() if rng is None else rng
    starts = rng.uniform(low, high, size=k)
    finals, losses = [], []
    for a0 in starts:
        res = gradient_descent(dL, float(a0), eta, L, max_iter=max_iter, tol=tol)
        finals.append(res.a_final)
        losses.append(float(L(res.a_final)) if res.converged else np.inf)
    finals, losses = np.array(finals), np.array(losses)
    i = int(np.argmin(losses))
    return RestartResult(starts, finals, losses, float(finals[i]), float(losses[i]))


def restart_success_probability(p: float, k: int) -> float:
    """P(at least one of k independent starts reaches the global minimum) = 1 - (1 - p)^k."""
    return 1.0 - (1.0 - p) ** k
