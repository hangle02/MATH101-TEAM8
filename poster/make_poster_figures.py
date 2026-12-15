"""Poster versions of the main figures: same data and fits as notebooks 01, 03 and 04,
with larger text and thicker lines so they can be read from 1-2 m on an 80 x 120 cm print.

Run from the repo root:  .venv/bin/python poster/make_poster_figures.py
Writes figures/poster_*.png.
"""

from __future__ import annotations

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

import matplotlib as mpl
import matplotlib.pyplot as plt
import numpy as np

from src import models as m
from src.data import load_caffeine_by_size, load_healy_elimination
from src.gd import gradient_descent
from src.plot_style import COLORS, DATA_COLOR, FIT_COLOR, apply_style, save

apply_style()
mpl.rcParams.update({
    "font.size": 19,
    "axes.titlesize": 19,
    "axes.labelsize": 19,
    "xtick.labelsize": 17,
    "ytick.labelsize": 17,
    "legend.fontsize": 16,
    "lines.linewidth": 3.2,
    "lines.markersize": 10,
    "axes.linewidth": 1.4,
    # match the poster's Times text
    "font.family": "serif",
    "font.serif": ["Times New Roman", "STIX Two Text", "DejaVu Serif"],
    "mathtext.fontset": "stix",
})

# ---- data and fits (same as the notebooks) ----
cup = load_caffeine_by_size()
x = cup["volume_ml"].to_numpy(float)
y = cup["caffeine_mg"].to_numpy(float)
a_lin = m.linear_closed_form(x, y)  # gradient descent reaches the same value (notebook 03)

elim = load_healy_elimination()
t = elim["time_since_peak_h"].to_numpy(float)
yv = elim["concentration"].to_numpy(float)
t_peak = float(elim["time_h"].iloc[0])
A = float(yv[0])
L = lambda a: m.exp_loss(a, t, yv, A)
dL = lambda a: m.exp_grad(a, t, yv, A)
c_loc = m.exp_second_derivative(-0.14, t, yv, A) / 2
a_exp = gradient_descent(dL, a0=-0.13, eta=0.5 / c_loc, L=L, max_iter=10000, tol=1e-12).a_final
c_loc = m.exp_second_derivative(a_exp, t, yv, A) / 2
t_half = m.half_life(a_exp)
N = 107 * np.exp(a_exp * (8.8 - t_peak))
print(f"a_lin = {a_lin:.6f}, a_exp = {a_exp:.6f}, T = {t_half:.2f} h, N = {N:.1f} mg, t_peak = {t_peak} h")

# ---- 1. cup: 4 Starbucks sizes and the line through the origin ----
fig, ax = plt.subplots(figsize=(6.4, 5))
xx = np.array([0, 650])
ax.plot(xx, a_lin * xx, color=FIT_COLOR, label=f"$C = {a_lin:.3f}\\,x$")
ax.scatter(x, y, s=140, color=DATA_COLOR, zorder=3, label="Starbucks UK")
for lab, xi, yi in zip(cup["size_label"], x, y):
    ax.annotate(lab, (xi, yi), textcoords="offset points", xytext=(-14, 12), ha="right", fontsize=15)
ax.set(xlim=(0, 650), ylim=(0, 380), xlabel="cup volume $x$ (ml)", ylabel="caffeine $C$ (mg)")
ax.legend(loc="upper left")
save(fig, "poster_cup_fit")

# ---- 2. body: elimination curve against Healy 1991 ----
fig, ax = plt.subplots(figsize=(6.4, 5))
tt = np.linspace(0, 48, 400)
ax.plot(tt, m.exp_model(a_exp, tt, A), color=FIT_COLOR, label="learned curve")
ax.plot(t, yv, "o", color=DATA_COLOR, label="Healy 1991")
ax.plot([0, t_half, t_half], [A / 2, A / 2, 0], color=COLORS[0], lw=2, ls=":")
ax.annotate(f"half-life {t_half:.2f} h", (t_half, A / 2), textcoords="offset points", xytext=(12, 10),
            color=COLORS[0], fontsize=16)
ax.set(xlim=(0, 48), ylim=(0, 4.5), xlabel="hours after the peak $t$ (h)", ylabel="plasma caffeine (mg/L)")
ax.legend(loc="upper right")
save(fig, "poster_body_fit")

# ---- 3. bedtime: caffeine left after one cup of each size ----
fig, ax = plt.subplots(figsize=(9, 5.7))
hh = np.linspace(0, 24, 600)
for (lab, vol), col in zip(zip(cup["size_label"], x), COLORS):
    D = a_lin * vol
    amount = np.where(hh < t_peak, D * hh / t_peak, D * np.exp(a_exp * (hh - t_peak)))
    ax.plot(hh, amount, color=col, label=f"{lab} ({vol:.0f} ml, {D:.0f} mg)")
ax.axhline(N, color="k", ls="--", lw=2.2, label=f"assumed threshold $N \\approx {N:.0f}$ mg")
ax.set(xlim=(0, 24), ylim=(0, 340), xticks=range(0, 25, 4),
       xlabel="hours after drinking (h)", ylabel="caffeine in the body (mg)")
ax.legend(loc="upper right")
save(fig, "poster_bedtime")

# ---- 4. loss shape (wide) and gradient descent from a good start (zoom) ----
res = gradient_descent(dL, a0=-0.05, eta=0.01, L=L, max_iter=5000, tol=1e-10)
fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(14, 5.5))
gw = np.linspace(-3.5, 0.03, 600)
ax1.plot(gw, [L(a) for a in gw], color="black")
ax1.plot([a_exp], [L(a_exp)], "*", color=FIT_COLOR, ms=22, label=f"bottom $a = {a_exp:.3f}$")
ax1.annotate("flat: slope almost 0", xy=(-2.6, L(-2.6)), xytext=(-3.4, 6.6),
             arrowprops=dict(arrowstyle="->", color="0.3", lw=1.8))
ax1.annotate("steep wall", xy=(0.0, 7.5), xytext=(-1.3, 7.2),
             arrowprops=dict(arrowstyle="->", color="0.3", lw=1.8))
ax1.set(ylim=(0, 8), xlabel="guess $a$ (1/h)", ylabel="loss $L(a)$ ((mg/L)$^2$)", title="Wide view: not a U shape")
ax1.legend(loc="lower left")
gz = np.linspace(-0.4, -0.03, 400)
ax2.plot(gz, [L(a) for a in gz], color="black")
ax2.plot(res.a, res.loss, "o", color=COLORS[0], ms=9)
for i in range(min(res.n_iter, 12)):
    ax2.annotate("", xy=(res.a[i + 1], res.loss[i + 1]), xytext=(res.a[i], res.loss[i]),
                 arrowprops=dict(arrowstyle="->", color=COLORS[0], lw=2))
ax2.plot([a_exp], [L(a_exp)], "*", color=FIT_COLOR, ms=22)
ax2.set(ylim=(0, 1.0), xlabel="guess $a$ (1/h)", ylabel="loss $L(a)$ ((mg/L)$^2$)",
        title="Zoom: steps from $a_0 = -0.05$")
fig.tight_layout()
save(fig, "poster_loss")

# ---- 4b. single-panel wide view of the body loss, for the side-by-side layout ----
fig, ax = plt.subplots(figsize=(6.4, 4.4))
ax.plot(gw, [L(a) for a in gw], color="black")
ax.plot([a_exp], [L(a_exp)], "*", color=FIT_COLOR, ms=22, label=f"true bottom $a = {a_exp:.3f}$")
ax.annotate("flat; further left, at $a \\approx -208$,\n$L' \\approx 0$ and the computer stops", xy=(-3.3, L(-3.3)), xytext=(-3.45, 5.6), fontsize=16,
            arrowprops=dict(arrowstyle="->", color="0.3", lw=1.8))
ax.annotate("steep\nwall", xy=(0.0, 7.2), xytext=(-1.0, 6.9), fontsize=16,
            arrowprops=dict(arrowstyle="->", color="0.3", lw=1.8))
ax.set(ylim=(0, 8), xlabel="guess $a$ (1/h)", ylabel="loss $L(a)$")
ax.legend(loc="lower left")
fig.tight_layout()
save(fig, "poster_loss_wide")

# ---- 5. learning rate on the cup loss (x in 100 ml): converge, zigzag, diverge ----
x100 = x / 100
c100 = m.linear_curvature(x100)
a_star100 = m.linear_closed_form(x100, y)
dL_cup = lambda a: m.linear_grad(a, x100, y)
fig, ax = plt.subplots(figsize=(6.4, 5.6))
for eta, col, lab in [(0.01, COLORS[0], "converges"), (0.04, COLORS[2], "zigzags, converges"),
                      (0.06, COLORS[3], "diverges")]:
    r = gradient_descent(dL_cup, a0=30.0, eta=eta, max_iter=12, tol=0)
    ax.plot(range(len(r.a)), r.a, "o-", color=col, lw=2.6, ms=8,
            label=f"$\\eta = {eta}$: $1-2c\\eta = {1 - 2 * c100 * eta:+.2f}$, {lab}")
ax.axhline(a_star100, color="k", ls="--", lw=2, label=f"best $a_* = {a_star100:.1f}$ mg per 100 ml")
ax.set(xlim=(0, 12), ylim=(-60, 160), xlabel="step $n$", ylabel="guess $a_n$ (mg per 100 ml)")
ax.legend(loc="upper center", bbox_to_anchor=(0.45, -0.2), fontsize=15, ncol=1, frameon=False)
fig.tight_layout()
save(fig, "poster_learning_rate")
print(f"cup loss in 100 ml units: c = {c100:.2f}, 1/c = {1 / c100:.4f}")

# ---- 6. two valleys: the start decides the minimum (tilted double well, eta = 0.05, as in the report) ----
Lw, dLw = m.double_well_loss, m.double_well_grad
fig, ax = plt.subplots(figsize=(6.4, 4.4))
aa = np.linspace(-1.75, 1.6, 500)
ax.plot(aa, Lw(aa), color="0.55", lw=3)
for a0, col in [(-0.5, COLORS[2]), (0.5, COLORS[3])]:
    r = gradient_descent(dLw, a0=a0, eta=0.05, L=Lw, max_iter=5000)
    ax.plot(r.a, Lw(r.a), "o", color=col, ms=7,
            label=f"$a_0 = {a0}$ → $a = {r.a_final:.2f}$")
gmin, lmin = m.DOUBLE_WELL_GLOBAL_MIN, m.DOUBLE_WELL_LOCAL_MIN
ax.annotate(f"best\n(loss {Lw(gmin):.2f})", xy=(gmin, Lw(gmin)), xytext=(-1.75, 1.6), fontsize=16,
            arrowprops=dict(arrowstyle="->", color="0.3", lw=1.8))
ax.annotate(f"worse\n(loss {Lw(lmin):.2f})", xy=(lmin, Lw(lmin)), xytext=(0.95, 2.6), fontsize=16,
            arrowprops=dict(arrowstyle="->", color="0.3", lw=1.8))
ax.set(ylim=(0, 3.6), xlabel="parameter $a$", ylabel="loss $L(a)$")
ax.legend(loc="upper left", fontsize=15)
fig.tight_layout()
save(fig, "poster_two_minima")

# ---- numbers quoted on the poster ----
D_tall = a_lin * 354
print(f"Tall: D = {D_tall:.1f} mg, left at 23:00 after 15:00 = {D_tall * np.exp(a_exp * (8 - t_peak)):.1f} mg")
print(f"Tall wait = {t_peak + m.time_to_drop_below(D_tall, a_exp, N):.2f} h")
bad = gradient_descent(dL, a0=0.05, eta=0.5 / c_loc, L=L, max_iter=10000, tol=1e-12)
print(f"false convergence from a0 = 0.05: a = {bad.a_final:.1f}, half-life = {m.half_life(bad.a_final) * 3600:.1f} s,"
      f" steps {bad.n_iter}, reason {bad.stop_reason}")
