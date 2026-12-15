"""Loss functions L(a) and hand-derived derivatives L'(a) for Project 2.

All losses are mean squared errors on the ORIGINAL y-values (guideline
requirement), each with exactly one adjustable parameter a.

Linear model       f_a(x) = a x
    L(a)  = (1/m) sum (a x_i - y_i)^2
    L'(a) = (2/m) sum x_i (a x_i - y_i)
    L is the parabola c (a - a*)^2 + d with c = mean(x^2), a* = sum(xy)/sum(x^2).

Exponential model  f_a(t) = A e^{a t},  A > 0 fixed
    L(a)  = (1/m) sum (A e^{a t_i} - y_i)^2
    L'(a) = (2/m) sum (A e^{a t_i} - y_i) * A t_i e^{a t_i}
    L'(a) = 0 has no closed-form solution.

Also: the quadratic test loss of Component 1.2, a loss whose L'(a) = 0 has no
closed-form solution (Component 1.3) and a two-minima function for Component 1.4.
"""

from __future__ import annotations

import numpy as np

# ---------------------------------------------------------------------------
# Component 1.2: quadratic loss  L(a) = c (a - a_star)^2 + d
# ---------------------------------------------------------------------------


def quadratic_loss(a, c, a_star, d=0.0):
    return c * (a - a_star) ** 2 + d


def quadratic_grad(a, c, a_star):
    return 2.0 * c * (a - a_star)


def quadratic_error_ratio(c, eta):
    """r = 1 - 2 c eta, so that e_{n+1} = r e_n."""
    return 1.0 - 2.0 * c * eta


# ---------------------------------------------------------------------------
# Component 1.3: a loss whose L'(a) = 0 cannot be solved with algebra
# ---------------------------------------------------------------------------


def no_formula_loss(a):
    """L(a) = a^2 + e^a.  Convex (L'' = 2 + e^a > 0), one minimum near a = -0.3517.

    L'(a) = 2a + e^a = 0 has no elementary solution (a* = -W(1/2), Lambert W).
    """
    return a ** 2 + np.exp(a)


def no_formula_grad(a):
    return 2.0 * a + np.exp(a)


# ---------------------------------------------------------------------------
# Component 1.4: function with two local minima of different heights
# ---------------------------------------------------------------------------


def double_well_loss(a):
    """Tilted double well L(a) = (a^2 - 1)^2 + a/2 + 1  (Component 1.4, report Section 1.4).

    (a^2 - 1)^2 has two equally deep minima at a = -1 and a = 1; the term a/2 tilts it,
    so the left minimum becomes the deeper (global) one and the right one the worse one.
    """
    return (a ** 2 - 1.0) ** 2 + 0.5 * a + 1.0


def double_well_grad(a):
    """L'(a) = 4a^3 - 4a + 1/2."""
    return 4.0 * a ** 3 - 4.0 * a + 0.5


def double_well_second_derivative(a):
    """L''(a) = 12a^2 - 4."""
    return 12.0 * a ** 2 - 4.0


# The critical points solve the cubic 4a^3 - 4a + 1/2 = 0, which has no simple closed form;
# its three real roots are computed numerically (about -1.0575, 0.1271, 0.9304).
DOUBLE_WELL_GLOBAL_MIN, DOUBLE_WELL_LOCAL_MAX, DOUBLE_WELL_LOCAL_MIN = (
    float(r) for r in np.sort(np.roots([4.0, 0.0, -4.0, 0.5]).real))


# ---------------------------------------------------------------------------
# Linear model  f_a(x) = a x
# ---------------------------------------------------------------------------


def linear_loss(a, x, y):
    x, y = np.asarray(x, float), np.asarray(y, float)
    return float(np.mean((a * x - y) ** 2))


def linear_grad(a, x, y):
    x, y = np.asarray(x, float), np.asarray(y, float)
    return float(2.0 * np.mean(x * (a * x - y)))


def linear_closed_form(x, y):
    """a* = sum(x y) / sum(x^2): the exact minimiser of the linear loss."""
    x, y = np.asarray(x, float), np.asarray(y, float)
    return float(np.sum(x * y) / np.sum(x * x))


def linear_curvature(x):
    """c = mean(x^2) in L(a) = c (a - a*)^2 + d.  GD converges iff 0 < eta < 1/c."""
    x = np.asarray(x, float)
    return float(np.mean(x * x))


# ---------------------------------------------------------------------------
# Exponential model  f_a(t) = A e^{a t},  A fixed
# ---------------------------------------------------------------------------


def exp_model(a, t, A):
    with np.errstate(over="ignore"):
        return A * np.exp(a * np.asarray(t, float))


def exp_loss(a, t, y, A):
    t, y = np.asarray(t, float), np.asarray(y, float)
    with np.errstate(over="ignore", invalid="ignore"):
        r = A * np.exp(a * t) - y
        val = np.mean(r ** 2)
    return float(val) if np.isfinite(val) else float("inf")


def exp_grad(a, t, y, A):
    t, y = np.asarray(t, float), np.asarray(y, float)
    with np.errstate(over="ignore", invalid="ignore"):
        e = np.exp(a * t)
        val = 2.0 * np.mean((A * e - y) * A * t * e)
    return float(val) if np.isfinite(val) else float("inf")


def exp_second_derivative(a, t, y, A):
    """L''(a) = (2/m) sum [ (A t e^{at})^2 + (A e^{at} - y) A t^2 e^{at} ].

    Near the minimum the loss looks like c (a - a*)^2 with c = L''(a*)/2,
    so the local learning-rate threshold is eta < 1/c = 2 / L''(a*).
    """
    t, y = np.asarray(t, float), np.asarray(y, float)
    e = np.exp(a * t)
    return float(2.0 * np.mean((A * t * e) ** 2 + (A * e - y) * A * t ** 2 * e))


def half_life(a):
    """t_1/2 = ln 2 / |a| for exponential decay (a < 0)."""
    return float(np.log(2.0) / abs(a))


def time_to_drop_below(D, a, N):
    """Smallest t with D e^{a t} <= N  (a < 0):  t = ln(N / D) / a."""
    if N >= D:
        return 0.0
    return float(np.log(N / D) / a)


# ---------------------------------------------------------------------------
# Utilities
# ---------------------------------------------------------------------------


def numeric_grad(f, a, h=1e-6):
    """Central difference (f(a+h) - f(a-h)) / (2h), used to check hand-derived L'."""
    return (f(a + h) - f(a - h)) / (2.0 * h)
