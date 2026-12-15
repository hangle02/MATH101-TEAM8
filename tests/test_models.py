"""Checks for the hand-derived derivatives and the gradient descent loop.

Run:  .venv/bin/python -m pytest -q
"""

import numpy as np
import pytest

from src import models as m
from src.data import load_healy_elimination
from src.gd import gradient_descent

X = np.array([237.0, 354.0, 473.0, 591.0])
Y = np.array([131.7, 209.8, 254.6, 324.2])
_ELIM = load_healy_elimination()
T = _ELIM["time_since_peak_h"].to_numpy()
C = _ELIM["concentration"].to_numpy()


@pytest.mark.parametrize("a", [-1.0, 0.0, 0.3, 0.55, 2.0])
def test_linear_grad_matches_numeric(a):
    num = m.numeric_grad(lambda s: m.linear_loss(s, X, Y), a, h=1e-5)
    assert m.linear_grad(a, X, Y) == pytest.approx(num, rel=1e-6)


@pytest.mark.parametrize("a", [-1.0, -0.13, -0.05, 0.0, 0.05])
def test_exp_grad_matches_numeric(a):
    num = m.numeric_grad(lambda s: m.exp_loss(s, T, C, 4.13), a, h=1e-6)
    assert m.exp_grad(a, T, C, 4.13) == pytest.approx(num, rel=1e-5, abs=1e-9)


def test_exp_second_derivative_matches_numeric():
    a = -0.13
    num = m.numeric_grad(lambda s: m.exp_grad(s, T, C, 4.13), a, h=1e-6)
    assert m.exp_second_derivative(a, T, C, 4.13) == pytest.approx(num, rel=1e-5)


def test_linear_loss_is_the_parabola():
    c, a_star = m.linear_curvature(X), m.linear_closed_form(X, Y)
    d = m.linear_loss(a_star, X, Y)
    for a in [-1.0, 0.2, 0.9]:
        assert m.linear_loss(a, X, Y) == pytest.approx(c * (a - a_star) ** 2 + d, rel=1e-10)
    assert m.linear_grad(a_star, X, Y) == pytest.approx(0.0, abs=1e-9)


@pytest.mark.parametrize("factor", [0.25, 0.5, 0.75, 0.99])
def test_quadratic_error_recurrence(factor):
    c, a_star = 2.0, 3.0
    eta = factor / c
    res = gradient_descent(lambda a: m.quadratic_grad(a, c, a_star), a0=0.0, eta=eta, max_iter=5, tol=0)
    e = res.a - a_star
    r = m.quadratic_error_ratio(c, eta)
    assert np.allclose(e[1:], r * e[:-1])


def test_gd_converges_below_threshold_and_diverges_above():
    c = m.linear_curvature(X)
    dL = lambda a: m.linear_grad(a, X, Y)
    L = lambda a: m.linear_loss(a, X, Y)
    ok = gradient_descent(dL, 0.0, 0.9 / c, L=L, max_iter=5000, tol=1e-10)
    bad = gradient_descent(dL, 0.0, 1.1 / c, L=L, max_iter=5000, tol=1e-10)
    assert ok.converged and ok.a_final == pytest.approx(m.linear_closed_form(X, Y), rel=1e-8)
    assert bad.diverged


@pytest.mark.parametrize("a", [-2.0, -0.35, 0.0, 1.0])
def test_no_formula_grad_matches_numeric(a):
    num = m.numeric_grad(m.no_formula_loss, a)
    assert m.no_formula_grad(a) == pytest.approx(num, rel=1e-6, abs=1e-9)


def test_no_formula_gd_finds_lambert_root():
    res = gradient_descent(m.no_formula_grad, a0=1.0, eta=0.1, L=m.no_formula_loss, tol=1e-10)
    assert res.stop_reason == "converged"
    assert res.a_final == pytest.approx(-0.351733711249, abs=1e-8)   # -W(1/2)


def test_double_well_critical_points():
    pts = [(m.DOUBLE_WELL_GLOBAL_MIN, -1.0574538, 0.4852464, "min"),
           (m.DOUBLE_WELL_LOCAL_MAX, 0.1270508, 2.0315022, "max"),
           (m.DOUBLE_WELL_LOCAL_MIN, 0.9304029, 1.4832515, "min")]
    for a, a_exp, L_exp, kind in pts:
        assert a == pytest.approx(a_exp, abs=1e-6)
        assert m.double_well_grad(a) == pytest.approx(0.0, abs=1e-10)
        assert m.double_well_loss(a) == pytest.approx(L_exp, abs=1e-6)
        assert (m.double_well_second_derivative(a) > 0) == (kind == "min")


@pytest.mark.parametrize("a", [-1.8, -0.5, 0.3, 1.4])
def test_double_well_grad_matches_numeric(a):
    num = m.numeric_grad(m.double_well_loss, a, h=1e-6)
    assert m.double_well_grad(a) == pytest.approx(num, rel=1e-6)


def test_double_well_start_decides_minimum():
    left = gradient_descent(m.double_well_grad, a0=-0.5, eta=0.05, L=m.double_well_loss)
    right = gradient_descent(m.double_well_grad, a0=0.5, eta=0.05, L=m.double_well_loss)
    assert left.a_final == pytest.approx(m.DOUBLE_WELL_GLOBAL_MIN, abs=1e-6)
    assert right.a_final == pytest.approx(m.DOUBLE_WELL_LOCAL_MIN, abs=1e-6)   # stuck in the worse minimum


def test_half_life_and_bedtime():
    assert m.half_life(-np.log(2) / 5) == pytest.approx(5.0)
    assert m.time_to_drop_below(200, -np.log(2) / 5, 50) == pytest.approx(10.0)
    assert m.time_to_drop_below(10, -0.1, 50) == 0.0


def test_random_restart_finds_global_minimum():
    from src.limitations import random_restart, restart_success_probability
    res = random_restart(m.double_well_grad, m.double_well_loss, eta=0.05, k=10,
                         low=-2, high=2, rng=np.random.default_rng(0))
    assert res.best_a == pytest.approx(m.DOUBLE_WELL_GLOBAL_MIN, abs=1e-6)
    assert restart_success_probability(0.5, 3) == pytest.approx(0.875)
