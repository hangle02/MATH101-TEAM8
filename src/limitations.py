
"""
Component 1.4: Limitations of Gradient Descent

Investigating multiple local minima, sensitivity to
initialization, and random restart gradient descent.
"""

import numpy as np

# 1. Loss function and derivatives

def loss(a):
    """
    L(a) = 3a^4 + 4a^3 - 12a^2 + 32
    """
    return (a + 2)**2 * (3*a**2 - 8*a + 8)


def gradient(a):
    """
    L'(a) = 12a(a + 2)(a - 1)
    """
    return 12 * a * (a + 2) * (a - 1)


def second_derivative(a):
    """
    L''(a) = 36a^2 + 24a - 24
    """
    return 36*a**2 + 24*a - 24


# 2. Conventional gradient descent

def gradient_descent(
    a0,
    eta=0.002,
    tol=1e-8,
    max_iter=10000
):
    """
    Perform gradient descent from an initial parameter a0.

    Parameters
    ----------
    a0 : float
        Initial parameter.
    eta : float
        Learning rate.
    tol : float
        Gradient convergence tolerance.
    max_iter : int
        Maximum number of iterations.

    Returns
    -------
    dict
        Final parameter, loss, iteration count,
        optimization history and convergence status.
    """

    a = float(a0)

    parameter_history = [a]
    loss_history = [loss(a)]

    converged = False
    status = "Maximum iterations reached"

    for i in range(max_iter + 1):

        grad = gradient(a)

        if not np.isfinite(grad):
            status = "Diverged"
            break

        if abs(grad) < tol:
            converged = True
            status = "Converged"
            break

        if i == max_iter:
            break

        # Gradient descent update
        a = a - eta * grad

        parameter_history.append(a)
        loss_history.append(loss(a))

        # Divergence detection
        if not np.isfinite(a) or abs(a) > 1e6:
            status = "Diverged"
            break

    return {
        "initial_point": a0,
        "final_point": a,
        "final_loss": loss_history[-1],
        "iterations": len(parameter_history) - 1,
        "parameter_history": np.array(parameter_history),
        "loss_history": np.array(loss_history),
        "converged": converged,
        "status": status
    }


# 3. Classification of convergence destinations

def classify_solution(a, tol=1e-6):
    """
    Classify a solution according to its proximity
    to the three known critical points.
    """

    if abs(a + 2) < tol:
        return "Global minimum"

    elif abs(a - 1) < tol:
        return "Local minimum"

    elif abs(a) < tol:
        return "Local maximum"

    else:
        return "Other"


# 4. Fixed-point stability analysis

def iteration_function(a, eta=0.002):
    """
    G(a) = a - eta * L'(a)
    """
    return a - eta * gradient(a)


def iteration_derivative(a, eta=0.002):
    """
    G'(a) = 1 - eta * L''(a)
    """
    return 1 - eta * second_derivative(a)


# 5. Random restart gradient descent

def random_restart(
    K,
    eta=0.002,
    tol=1e-8,
    max_iter=10000,
    bounds=(-3, 3),
    seed=None
):
    """
    Perform K independent gradient descent runs
    and retain the converged solution with the lowest loss.

    Parameters
    ----------
    K : int
        Number of independent runs.
    bounds : tuple
        Initialization interval.
    seed : int or None
        Random seed for reproducibility.
    """

    if K < 1:
        raise ValueError("K must be at least 1.")

    rng = np.random.default_rng(seed)

    initial_points = rng.uniform(
        bounds[0],
        bounds[1],
        size=K
    )

    results = []

    for a0 in initial_points:

        result = gradient_descent(
            a0=a0,
            eta=eta,
            tol=tol,
            max_iter=max_iter
        )

        results.append(result)

    converged_results = [
        result for result in results
        if result["converged"]
    ]

    if not converged_results:
        raise RuntimeError("No run converged.")

    best_result = min(
        converged_results,
        key=lambda result: result["final_loss"]
    )

    total_iterations = sum(
        result["iterations"]
        for result in results
    )

    return {
        "K": K,
        "initial_points": initial_points,
        "best_point": best_result["final_point"],
        "best_loss": best_result["final_loss"],
        "total_iterations": total_iterations,
        "success": (
            classify_solution(best_result["final_point"])
            == "Global minimum"
        ),
        "all_results": results
    }


# 6. Theoretical benchmarks

def theoretical_success_rate(K, p=0.5):
    """
    Probability of finding the global minimum
    in K independent runs.
    """
    return 1 - (1 - p)**K


def theoretical_expected_loss(K, p=0.5):
    """
    Expected best loss after K independent runs.

    Global minimum loss: 0
    Local minimum loss: 27
    """
    return 27 * (1 - p)**K
