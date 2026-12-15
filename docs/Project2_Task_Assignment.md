# Task Assignment — Project 2 (Team 8, 4 members)

Topic: *How long does your coffee stay in your body?*
Related documents: [Main plan](Project2_Plan.md) · [Caffeine proposal](Project2_Caffeine_Proposal.md) · [Guideline](Math_101_Project_Guidelines.pdf)

> The team went from 5 to 4 members; role M2 was removed and its tasks were reassigned: Component 1.4 to M3, the pharmacology background and Section 2.1 to M4. Role IDs M1, M3, M4, M5 are kept so that task IDs stay stable. Deadlines are in weeks from the start; replace them with real dates once the deadlines are known.

---

## 1. Roles

| ID | Role | Owner | Guideline parts | Cross-reviews |
|---|---|---|---|---|
| **M1** | Core math | Ta Thi Thao | C1.1, C1.2, C1.3 | M3 |
| **M3** | Limitations, data & interpretation | Le Thu Hang | C1.4, data, C2.4 | M1 (C1.4), M4 (data) |
| **M4** | Application & code | Nguyen Ngoc Anh Thu | C2.1 (incl. pharmacology background), C2.2, C2.3 | M3 |
| **M5** | Presentation & integration | Nguyen Thi Hai An | C2.5, demo, poster, report editing | Whole team (consistency check) |

**Ground rules**
- Everyone **writes the report section for their own work** (don't leave it all to M5). M5 only assembles and edits.
- Every formula and figure is **checked by at least one other member** before it goes into the report.
- Whoever uses a source **adds the citation** to `docs/references.md` right away.

---

## 2. Tasks per member

### M1 — Core math
| ID | Task | Output | Due |
|---|---|---|---|
| T1.1 | Explain sign of $L'(a)$ ↔ downhill direction; meaning of $a_{n+1}=a_n-\eta L'(a_n)$ | Write-up + tangent-line figure | Week 2 |
| T1.2 | Show that a large step can increase the loss (concrete numerical example on a parabola) | Example + small/large step figure | Week 2 |
| T1.3 | Prove $e_{n+1}=(1-2c\eta)e_n$; table of convergence / oscillation / divergence | Full solution + table | Week 2 |
| T1.4 | Numerical experiments for T1.3 (using M4's `gd` function): zig-zag path on the parabola, $\lvert e_n\rvert$ vs $n$ (log scale) | Notebook `notebooks/01_core_math.ipynb` + figures | Week 3 |
| T1.5 | Compare gradient descent with solving $L'(a)=0$ directly; when iteration helps (link to the exponential model) | Write-up | Week 3 |
| T1.6 | Write Component 1 (sections 1.1–1.3) of the report | Draft | Week 4 |

### M3 — Limitations, data & interpretation
| ID | Task | Output | Due |
|---|---|---|---|
| T3.1 | ✅ Initial data collected (see `docs/data_sources.md`). Review `data/caffeine_by_size.csv` and try to add more **verified** sizes/brands of brewed coffee beyond the 4 Starbucks points | Updated CSV + `data/README.md` entries | Week 1 |
| T3.2 | ✅ Done (`data/healy1991_elimination.csv`). Prepare the main exponential data: from `data/caffeine_pk_healy1991.csv` cut from the peak (0.75 h), shift time, set $A = 4.13$ mg/L | `data/healy1991_elimination.csv` | Week 1 |
| T3.3 | (Optional) Spot-check the PK-DB digitization: compare a few Healy 1991 values with the figure in the free paper (PMC245075) | Short note in `data/README.md` | Week 2 |
| T3.5 | Interpret results: meaning & units of $a_1$, $a_2$; half-life; latest drinking time $t>\ln(N/D)/a$ for several scenarios (cup size, threshold $N$, half-life) | Scenario table + write-up | Week 4 |
| T3.6 | (Extension) Fit $a$ on the backup caffeine datasets (Perera 2011, Kaplan 1997) and compare half-lives with Healy 1991; optionally all 12 `Theoph` subjects for individual variation | Figure + paragraph | Week 4 |
| T3.7 | ✅ Done. Two-minima function: tilted double well $L(a)=(a^2-1)^2+\tfrac12 a+1$; $L'$, critical points (intermediate value theorem + numerical roots), global minimum | Solution | Week 2 |
| T3.8 | ✅ Done. Run GD from many $a_0$ and several $\eta$; plot "starting point → minimum reached" | Notebook `notebooks/02_local_minima.ipynb` + figures | Week 3 |
| T3.9 | ✅ Done. Explain why GD stays fixed at a differentiable local minimum ($L'=0$ ⇒ fixed point) and local stability | Write-up | Week 3 |
| T3.10 | ✅ Done. Escaping a poor local minimum: random restarts (with citation), and when a local minimum is sufficient | Write-up + sources | Week 3 |
| T3.11 | ✅ Done. Write section 1.4 of the report | Draft | Week 4 |

### M4 — Application & code
| ID | Task | Output | Due |
|---|---|---|---|
| T4.1 | ✅ Done. Write shared function `gd(dL, a0, eta, max_iter, tol)` returning the history of $a_n$ and $L(a_n)$; shared plot style | `src/gd.py`, `src/plot_style.py` | **Week 1** (M1, M3 depend on it) |
| T4.2 | ✅ Done. Set up the environment: `requirements.txt`, folder structure | Working repo | Week 1 |
| T4.3 | ✅ Done. Implement $L$, $L'$ for both models; check $L'$ with finite differences | `src/models.py` | Week 2 |
| T4.4 | ✅ First version: `notebooks/03_linear_fit.ipynb`. Linear model: compare GD with the closed-form $a_*$; predict the threshold $\eta<1/c$ and verify | Notebook `notebooks/03_linear_fit.ipynb` | Week 3 |
| T4.5 | ✅ First version: `notebooks/04_exp_fit.ipynb`. Exponential model: experiments with several $\eta$ and $a_0$; loss vs iteration; fitted curve vs data; residual plot | Notebook `notebooks/04_exp_fit.ipynb` | Week 3 |
| T4.6 | Export all final figures (same style, axis labels with units) | `figures/*.png` | Week 4 |
| T4.7 | Write Component 2 sections 2.2–2.3 of the report | Draft | Week 4 |
| T4.8 | Describe the application, data, assumptions; justify the line through the origin and the choice of $A$ (report Section 2.1) | Write-up | Week 3 |
| T4.9 | Pharmacology background: why caffeine elimination is exponential ($y'=ay$), literature half-life, factors that change it (in Section 2.1) | Write-up + sources | Week 3 |

### M5 — Presentation & integration
| ID | Task | Output | Due |
|---|---|---|---|
| T5.1 | Create the report outline + shared conventions (notation, units, citation style); create `docs/references.md` | Report template | Week 1 |
| T5.2 | Ask the instructor: deadlines, rubric, length, language, poster size; confirm the caffeine topic is accepted | Plan update | Week 1 |
| T5.3 | Interactive demo: choose cup size + drinking time → remaining-caffeine curve & suitable bedtime; controls for $\eta$, $a_0$ to watch GD step by step | `demo/` (rough version in week 3 with placeholder numbers, final in week 4) | Week 4 |
| T5.4 | Write the comparison of the two models (sensitivity, direct solvability) based on M4's results | Write-up | Week 4 |
| T5.5 | Assemble & edit the report; check notation, units and citations are consistent | Final report | Week 5 |
| T5.6 | Design the poster, create the QR code to the demo, test it on a phone | Poster | Week 5 |

---

## 3. Dependencies

```
Week 1:  T4.1 gd.py ──────────────┬──► T1.4 (M1)  ──┐
         T3.1, T3.2 data ─────────┼──► T4.4, T4.5 ──┼──► T3.5 interpretation ──► T5.4 comparison
                                  └──► T3.8 (M3)    │                              │
         T5.1 template ─────────────────────────────────────────────────────────► T5.5 assemble report
                                                    └──► T4.6 figures ──────────► T5.6 poster
                                       T5.3 demo (rough, placeholder numbers) ──► final numbers
```

**The two tasks that block the most people — must be done in week 1:**
1. `src/gd.py` (M4)
2. Caffeine-by-size data + pre-cut Healy 1991 elimination data (M3)

---

## 4. Timeline & team check-ins

| Week | Milestone | End-of-week check-in |
|---|---|---|
| **1** | Repo + `gd.py` + both datasets + report template + questions to instructor | Everyone can run `gd.py` on their machine |
| **2** | Math solutions C1.1–1.3, two-minima function, pharmacology background, `models.py` | Cross-review math solutions (M1↔M3) |
| **3** | All notebooks run; rough demo | Review all figures, choose poster figures |
| **4** | Everyone submits a draft of their section; final figures; final demo | Cross-read drafts |
| **5** | Final report; poster; presentation rehearsal (each member presents their part) | Dress rehearsal + print poster |

---

## 5. Working conventions

- **Git:** each member works on their own branch (`m1-quadratic`, `m4-gd-core`, ...), opens a pull request, and has their cross-reviewer approve before merging into `main`.
- **Notation:** parameter $a$, learning rate $\eta$, starting value $a_0$, loss $L(a)$, solution $a_*$, error $e_n = a_n - a_*$, caffeine in the cup $D$, sleep threshold $N$.
- **Units:** volume ml, caffeine mg, concentration mg/L, time hours.
- **Data:** every file in `data/` has a matching entry in `data/README.md` with source, retrieval date and processing steps. Simulated data is clearly marked **"simulated"**.
- **Figures:** use `src/plot_style.py`; axes labeled with units; save PNGs to `figures/` with descriptive names (`linear_loss_vs_iter.png`).

---

## 6. Progress tracker

| IDs | Member | Status |
|---|---|---|
| T1.1–T1.6 | M1 | ☑ ☑ ☑ ☑ ☑ ☑ (report §1.1–1.3, `01_core_math.ipynb`) |
| T3.1–T3.11 | M3 | ☑ ☑ ☐ – ☑ ☐ ☑ ☑ ☑ ☑ ☑ (report §1.4 and §2.6, `02_local_minima.ipynb`; T3.4 moved to M4 as T4.8) |
| T4.1–T4.9 | M4 | ☑ ☑ ☑ ☑ ☑ ☑ ☑ ☑ ☑ (report §2.1–2.5) |
| T5.1–T5.6 | M5 | ☐ ☐ ☑ ☑ ☐ ☐ (T5.3 demo, T5.4 report §2.6 first version; T5.5: `report/main.tex` is the single report) |
