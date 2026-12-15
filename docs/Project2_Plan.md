# Project 2 — How does a computer learn? Gradient descent

**Project plan — MATH101 Team 8**
Requirements source: [Math_101_Project_Guidelines.pdf](Math_101_Project_Guidelines.pdf) (pages 3–4)

> **Guiding question:** How can derivatives improve a prediction, and when might the process fail?

---

## 0. Deliverables overview

| Deliverable | Notes |
|---|---|
| **Short written report** | Covers Component 1 + Component 2, with citations |
| **Poster** | Visual presentation; group presentation |
| **Code / spreadsheet** | Gradient descent implementation; we must *explain the underlying mathematics* |
| **Demo (recommended)** | Not required for Project 2, but an interactive demo (QR code on the poster) strengthens the presentation |
| **References** | Cite data, mathematical background, images, and adapted code |

General requirements to keep in mind:
- The project must include **our own analysis / modeling choices**, not just reproduce a class example.
- Data: own measurements, published data, or simulated data **clearly labeled as simulated**.
- Assessment rubric and detailed submission requirements will be provided separately → **track them and update this plan when available**.

---

## 1. Component 1 — Mathematical model and analysis

### 1.1 The geometric idea
**To do:**
- Explain the sign of $L'(a)$: if $L'(a) > 0$ the function is increasing → downhill is to the **left**; if $L'(a) < 0$ → to the **right**. Hence the step $-\eta L'(a)$ always points downhill.
- Explain the update rule $a_{n+1} = a_n - \eta L'(a_n)$, $\eta > 0$: the direction comes from the sign of the derivative, the step size is proportional to $|L'(a_n)|$ (steeper slope → longer step; near the bottom the steps shrink automatically).
- Explain why **a large step can increase the loss** even though its initial direction is downhill: the derivative is only *local* information (the linear approximation $L(a+h) \approx L(a) + L'(a)h$ only holds for small $h$) → a large step "jumps over" the bottom onto the opposite slope, higher than the starting point.
- **Figure:** parabola + tangent line + one small step (loss decreases) and one large step (loss increases).

### 1.2 Learning rate analysis for $L(a) = c(a-a_*)^2 + d$
**To do (solution sketched):**
- $L'(a) = 2c(a - a_*)$. Let the error be $e_n = a_n - a_*$:
  $$e_{n+1} = e_n - \eta \cdot 2c\, e_n = (1 - 2c\eta)\, e_n \;\Rightarrow\; e_n = (1-2c\eta)^n e_0.$$
- Classification by $r = 1 - 2c\eta$:

| Range of $\eta$ | $r$ | Behavior |
|---|---|---|
| $0 < \eta < \frac{1}{2c}$ | $0 < r < 1$ | **Monotone** convergence (from one side) |
| $\eta = \frac{1}{2c}$ | $r = 0$ | Reaches $a_*$ **in exactly one step** |
| $\frac{1}{2c} < \eta < \frac{1}{c}$ | $-1 < r < 0$ | Converges but **oscillates** around $a_*$ |
| $\eta = \frac{1}{c}$ | $r = -1$ | Oscillates forever between $a_* \pm e_0$ |
| $\eta > \frac{1}{c}$ | $r < -1$ | **Diverges** (oscillation with growing amplitude) |

- Also: $L(a_n) - d = c\,e_n^2 = c\,r^{2n} e_0^2$ → the loss decreases geometrically with ratio $r^2$.
- **Figures:** (a) zig-zag ("cobweb") path of $a_n$ on the parabola for 4–5 values of $\eta$; (b) $|e_n|$ vs $n$ (log scale) to show convergence speed.
- Pick a concrete numerical example, e.g. $c = 2, a_* = 3, d = 1$ → thresholds $\eta = 0.25$ and $\eta = 0.5$.

### 1.3 Comparison with solving $L'(a) = 0$ directly
**To do:**
- For a quadratic: solving directly gives $a_*$ immediately → gradient descent is "unnecessary".
- When $L'(a) = 0$ is hard or impossible to solve in closed form (e.g. the exponential model loss in Component 2, or models with many parameters): iteration only requires **evaluating $L'$ at a point**, not solving an equation.
- Also mention: each step is cheap and the method scales to millions of parameters (real machine learning); drawbacks: choosing $\eta$, number of steps, stopping criterion, possibly getting stuck in a local minimum.
- (Optional) mention Newton's method as another iterative method for comparison.

### 1.4 Limitation: multiple local minima
**To do:**
- Construct a function with two local minima of **different heights**, e.g. $L(a) = a^4 - 4a^2 + a$ (or our own design). Compute $L'$, find the critical points (numerically if needed), identify the global minimum.
- Experiment: run GD from many starting points $a_0$ → plot "starting point → minimum reached" (basin of attraction).
- Explain why the algorithm **stays fixed** at a differentiable local minimum: $L'(a_*) = 0 \Rightarrow a_{n+1} = a_n - \eta\cdot 0 = a_n$ (fixed point); nearby, every step points back toward $a_*$.
- Choose **one** of two directions (with citations):
  - **Escaping a poor local minimum:** random restarts / multi-start, momentum, simulated annealing, noise in stochastic gradient descent (random restart is the simplest to implement).
  - **When a local minimum is sufficient:** when the loss difference is smaller than measurement error / required accuracy; in deep learning many local minima have nearly equal loss.
- Suggested sources: Goodfellow, Bengio, Courville — *Deep Learning* (2016), Ch. 4 & 8; Ruder (2016) *An overview of gradient descent optimization algorithms* (arXiv:1609.04747).

---

## 2. Component 2 — Application: fitting two one-parameter models

We must fit **both** models: $f_a(x) = ax$ and $f_a(x) = Ae^{ax}$ (A fixed, A > 0).

### 2.1 Application & data — DECIDED: "How long does your coffee stay in your body?"
Full details: [Project2_Caffeine_Proposal.md](Project2_Caffeine_Proposal.md)

| Model | Application | Data | Fallback |
|---|---|---|---|
| Linear $C = ax$ | Caffeine (mg) vs cup volume (ml). Through the origin since 0 ml ⇒ 0 mg. $a$ = caffeine concentration (mg/ml). | Starbucks UK brewed coffee, 4 sizes (`data/caffeine_by_size.csv`) | Add more verified brands/sizes to get beyond 4 points |
| Exponential $y = Ae^{at}$ | Caffeine plasma concentration during the elimination phase. $A$ = peak concentration, $a<0$, compute the **half-life**. Application: the latest time to drink coffee. | **Healy et al. 1991**: 200 mg oral caffeine, plasma, 0–48 h (`data/caffeine_pk_healy1991.csv`) | Perera 2011, Kaplan 1997, then R `Theoph` (all in `data/`) |

Sources, verification and caveats: [data_sources.md](data_sources.md) and [../data/README.md](../data/README.md).

Linking the two models: the caffeine amount $D$ from the linear model is the starting value of the elimination curve $De^{at}$ (work with **amount in mg**, not concentration, so the units match).

### 2.2 Loss functions and derivatives
- **Linear:**
  $L(a) = \frac{1}{m}\sum (a x_i - y_i)^2$, $\;L'(a) = \frac{2}{m}\sum x_i(a x_i - y_i)$.
  → $L$ is a **parabola** of the form $c(a-a_*)^2 + d$ with $c = \frac{1}{m}\sum x_i^2$, $a_* = \frac{\sum x_i y_i}{\sum x_i^2}$ → **direct link to 1.2**: convergence threshold $\eta < 1/c = m/\sum x_i^2$ (predict it first, then verify with code!).
- **Exponential:**
  $L(a) = \frac{1}{m}\sum (A e^{a t_i} - y_i)^2$, $\;L'(a) = \frac{2}{m}\sum (A e^{a t_i} - y_i)\, A t_i e^{a t_i}$.
  → $L'(a) = 0$ **has no closed-form solution** → link to 1.3.
- **Choosing A:** fit only from the peak onward, shift the time origin to the peak, $A$ = measured peak concentration (Healy 1991: $A = 4.13$ mg/L at 0.75 h); discuss the effect of error in the peak value.
- **Scaling note (linear):** with $x$ in ml, $c = \frac1m\sum x_i^2 \approx 1.9\times10^5$, so GD converges only for $\eta < 5.3\times10^{-6}$. Show this, then rescale $x$ (e.g. units of 100 ml) and show how the threshold changes.
- Guideline note: use squared errors in the **original y-values**, do NOT take logarithms and fit a line (that minimizes a different loss). A log-fit may be used only *for comparison* or to choose $a_0$.

### 2.3 Gradient descent implementation
- Tools: **Python (Jupyter notebooks: numpy + matplotlib)** as the main tool; optionally a Google Sheets version to illustrate individual steps on the poster.
- Required experiments:
  - Several **learning rates** (below, near, and above the threshold) and several **starting values** $a_0$.
  - **Loss vs iteration** plots for each configuration.
  - **Fitted curve vs data** plots.
  - Stopping criterion: $|L'(a_n)| < \varepsilon$ or a maximum number of iterations.
- Checks: linear model against the closed-form $a_*$; exponential model by comparing GD results from different $a_0$ (optionally cross-check with `scipy.optimize`, for verification only).
- Exponential model observation: $L'$ can be very large when $a$ is far from the solution (because of $e^{at}$) → sensitive to $\eta$ and $a_0$, risk of overflow → record and explain.

### 2.4 Interpreting results
- **Meaning & units of $a$:** linear: mg/ml (caffeine concentration of the drink); exponential: 1/hour (elimination rate).
- **Half-life:** from $Ae^{a t_{1/2}} = \tfrac12 A$ ⇒ $t_{1/2} = \frac{\ln 2}{|a|}$. Compute it and compare with the value published for the same data (Healy 1991: 4.8 ± 1.1 h) and with the general literature range (about 3–7 h; ~5 h typical).
- **Latest drinking time:** $De^{at} < N \iff t > \ln(N/D)/a$, with a threshold $N$ chosen by the team; study the sensitivity to $N$ and to the half-life.

### 2.5 Comparing the two models (discussion)
- Which model's best parameter can be found **directly** (linear: yes; exponential: no).
- **Sensitivity** to $\eta$ and $a_0$: the linear model has a clear threshold $1/c$; for the exponential model the curvature changes with $a$ → no single fixed threshold.
- Limitations: caffeine content varies with brewing; the absorption and distribution phases do not follow a single exponential; Healy 1991 is a mean curve of 16 men after repeated daily doses, digitized from a figure; the linear dataset has only 4 points; half-life varies between individuals; the "can sleep" threshold is an assumption.
- Note: the application does not need to exhibit the local-minimum limitation.

---

## 3. Demo & poster

- **Interactive demo (proposed):** a small web page (HTML/JS) or notebook: choose cup size and drinking time → see remaining caffeine and a suitable bedtime; plus sliders for $\eta$, $a_0$ to watch GD step along the loss curve and the loss vs iteration plot. Put a **QR code** on the poster or bring a laptop.
- **Suggested poster layout:**
  1. Question + "standing on the loss curve" figure
  2. Update rule & geometric meaning
  3. $\eta$ classification table (1.2) + zig-zag figure
  4. Two-minima function + basin of attraction
  5. Linear application: data, fit, loss curve
  6. Exponential application: data, fit, half-life, latest coffee time
  7. Comparison, limitations, conclusion + QR + references

---

## 4. Team roles (4 members)

> Detailed tasks, deadlines and dependencies: [Project2_Task_Assignment.md](Project2_Task_Assignment.md)

| Role | Main responsibilities |
|---|---|
| **M1 — Core math** (Ta Thi Thao) | 1.1, 1.2, 1.3; write the theory sections of the report |
| **M3 — Limitations & data** (Le Thu Hang) | 1.4 (two-minima function, escaping local minima, citations); maintain `data/` (Healy 1991 main, backups), resolve the data license, extend the cup-size data; 2.4 |
| **M4 — Application & code** (Nguyen Ngoc Anh Thu) | 2.1 (application, assumptions, pharmacology background for caffeine); shared GD code, all fits and figures, $\eta$/$a_0$ experiments; 2.2–2.3 |
| **M5 — Presentation** (Nguyen Thi Hai An) | Interactive demo + QR, poster design, report assembly and editing; 2.5 |

Every formula is checked by at least one other member.

---

## 5. Timeline (adjust to the real deadlines)

| Week | Milestone |
|---|---|
| **1** | Repo + shared GD code + both datasets + report template; ask the instructor about deadlines/rubric |
| **2** | Solutions for 1.1–1.3, two-minima function, pharmacology background, model code |
| **3** | All notebooks run; first version of the demo |
| **4** | Each member submits a draft of their section; final figures; final demo |
| **5** | Final report; poster; presentation rehearsal; print poster + test QR |

---

## 6. Planned folder structure

```
MATH101-TEAM8/
├── docs/
│   ├── Math_101_Project_Guidelines.pdf
│   ├── Project2_Plan.md               ← this file
│   ├── Project2_Caffeine_Proposal.md
│   ├── Project2_Task_Assignment.md
│   └── references.md
├── data/                               # CSV data + data/README.md (sources, processing)
├── notebooks/                          # Jupyter notebooks for experiments
├── src/                                # shared Python code (gd.py, models.py, plot_style.py)
├── figures/                            # exported figures for report & poster
├── demo/                               # interactive demo (HTML/JS)
├── report/                             # written report
└── poster/
```

---

## 7. Requirements checklist

**Component 1**
- [ ] Sign of $L'(a)$ ↔ downhill direction; explain $a_{n+1} = a_n - \eta L'(a_n)$
- [ ] Why a large step can increase the loss
- [ ] $e_{n+1} = (1-2c\eta)e_n$; convergence / oscillation / divergence; graphical illustration
- [ ] Compare GD with solving $L'(a)=0$; when iteration is useful
- [ ] Function with two local minima of different heights; effect of starting point
- [ ] Explain why GD stays fixed at a differentiable local minimum
- [ ] Research escaping a poor local minimum **or** when a local minimum is sufficient — with citations

**Component 2**
- [ ] Describe application, data, assumptions, why the model fits; justify the line through the origin
- [ ] Explain how $A$ is determined
- [ ] MSE loss and $L'(a)$ for both models
- [ ] Implement GD; compare learning rates & starting values
- [ ] Loss vs iteration plots; fitted curves vs data
- [ ] Meaning & units of $a$; half-life
- [ ] Compare the two models: sensitivity, whether the best parameter can be found directly
- [ ] Squared errors in the original $y$ (no log fit)

**General**
- [ ] Simulated data (if any) clearly labeled
- [ ] All sources cited (data, math, images, code)
- [ ] Short report + poster (+ QR demo)

---

## 8. Open questions for the instructor / team
- Report deadline and poster presentation date?
- Assessment rubric, report length, poster size?
- Report language (English/Vietnamese)? Format (LaTeX/Word)?
- Is the caffeine application (different from the guideline examples) acceptable?
- Is a published, digitized mean curve (Healy 1991) acceptable as "published data"?
