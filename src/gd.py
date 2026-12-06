"""Hand-written one-parameter gradient descent.

Update rule (Project 2 guideline):
    a_{n+1} = a_n - eta * L'(a_n),   eta > 0

The function keeps the full history so notebooks can plot loss vs iteration,
the path of a_n, and the error ratio e_{n+1} / e_n.
"""

from __future__ import annotations

from dataclasses import dataclass, field
from typing import Callable, Optional

import numpy as np


@dataclass
class GDResult:
    """History and outcome of one gradient descent run."""

    a: np.ndarray            # a_0, a_1, ..., a_n
    loss: np.ndarray         # L(a_0), ..., L(a_n)   (nan if no loss function given)
    grad: np.ndarray         # L'(a_0), ..., L'(a_n)
    eta: float
    stop_reason: str         # "converged" | "max_iter" | "diverged"
    params: dict = field(default_factory=dict)

    @property
    def a_final(self) -> float:
        return float(self.a[-1])

    @property
    def n_iter(self) -> int:
        """Number of update steps taken."""
        return len(self.a) - 1

    @property
    def converged(self) -> bool:
        return self.stop_reason == "converged"

    @property
    def diverged(self) -> bool:
        return self.stop_reason == "diverged"


def gradient_descent(
    dL: Callable[[float], float],
    a0: float,
    eta: float,
    L: Optional[Callable[[float], float]] = None,
    max_iter: int = 1000,
    tol: float = 1e-8,
    blowup: float = 1e8,
) -> GDResult:
    """Run a_{n+1} = a_n - eta * dL(a_n) starting from a0.

    Parameters
    ----------
    dL : derivative L'(a) of the loss.
    a0 : starting value.
    eta : learning rate (> 0).
    L : the loss itself (optional, only used for recording L(a_n)).
    max_iter : maximum number of update steps.
    tol : stop when |L'(a_n)| < tol  ("converged").
    blowup : stop when |a_n| > blowup or a value becomes inf/nan ("diverged").

    Returns
    -------
    GDResult with the full history (including a_0).
    """
    if eta <= 0:
        raise ValueError("eta must be positive")

    def loss_of(a: float) -> float:
        return float(L(a)) if L is not None else float("nan")

    a = float(a0)
    a_hist, loss_hist, grad_hist = [a], [loss_of(a)], []
    stop_reason = "max_iter"

    for _ in range(max_iter):
        g = float(dL(a))
        grad_hist.append(g)
        if not np.isfinite(g):
            stop_reason = "diverged"
            break
        if abs(g) < tol:
            stop_reason = "converged"
            break
        a = a - eta * g
        a_hist.append(a)
        loss_hist.append(loss_of(a))
        if (not np.isfinite(a)) or abs(a) > blowup or (L is not None and not np.isfinite(loss_hist[-1])):
            stop_reason = "diverged"
            break
    else:
        # loop finished without break: record the gradient at the last point
        grad_hist.append(float(dL(a)))

    # make grad the same length as a (gradient at every recorded point)
    if len(grad_hist) < len(a_hist):
        last = float(dL(a_hist[-1])) if np.isfinite(a_hist[-1]) else float("nan")
        grad_hist.append(last)

    return GDResult(
        a=np.array(a_hist),
        loss=np.array(loss_hist),
        grad=np.array(grad_hist[: len(a_hist)]),
        eta=float(eta),
        stop_reason=stop_reason,
        params=dict(a0=float(a0), eta=float(eta), max_iter=max_iter, tol=tol),
    )
