# How long does your coffee stay in your body?

**MATH101 — Project 2: How does a computer learn? Gradient descent**
Team 8 · Members: _(fill in names and roles M1–M5)_

> **Draft status (2026-12-09).** Built only from material already in the repository: `notebooks/03_linear_fit.ipynb`, `notebooks/04_exp_fit.ipynb`, `docs/`, `data/README.md`, `figures/` and `demo/`. Every number below was copied from the notebook outputs and re-computed once as a check. Sections marked **PENDING** have no finished work in the repository yet; they list what the guideline requires and who owns the task in `docs/Project2_Task_Assignment.md`.
> Open questions that may change this document: report language, length limit and format (LaTeX or Word) have not been confirmed with the instructor (T5.2).

---

## Abstract

> **PENDING (M5, write last).** Needs the results of Component 1. A draft for the Component 2 part, ready to use:
>
> We let a computer "learn" two caffeine parameters with hand-written gradient descent. A line through the origin fitted to four Starbucks brewed-coffee sizes gives a caffeine concentration of $a \approx 0.553$ mg/ml. An exponential decay fitted to published blood-concentration data (Healy et al., 1991) gives an elimination rate $a \approx -0.143$ /h, i.e. a half-life of 4.83 h, close to the published $4.8 \pm 1.1$ h. The linear loss is an exact parabola, so the learning-rate theory predicts exactly when gradient descent converges, oscillates or diverges; the exponential loss is not, and there the starting value decides whether gradient descent succeeds. Combining the two models with an assumed sleep threshold, a Tall coffee (≈196 mg) needs about 13 h to fall below the threshold.

---

## 1. Introduction

Students often drink coffee in the afternoon to study, then lie awake at night. We ask two questions:

1. How much more caffeine does a bigger cup contain?
2. How long does caffeine stay in the body, and what is the latest time to drink coffee and still fall asleep?

Both answers come from letting the computer learn a single parameter $a$ from data with gradient descent (guiding question of Project 2: *how can derivatives improve a prediction, and when might the process fail?*).

```
cup-size data   ──GD──► a₁ (mg/ml)   ──► caffeine in your cup  D = a₁·x
blood data      ──GD──► a₂ (1/h)     ──► half-life = ln 2 / |a₂|
                                          │
                   D·e^(a₂·t) < N ?  ──►  latest coffee before bedtime
```

**Notation and units** (used throughout): parameter $a$, learning rate $\eta$, starting value $a_0$, loss $L(a)$, minimiser $a_*$, error $e_n = a_n - a_*$, caffeine in the cup $D$ (mg), sleep threshold $N$ (mg). Volume in ml, caffeine in mg, concentration in mg/L, time in hours.

---

## 2. Component 1 — Mathematical model and analysis

> **PENDING — the whole of Component 1.** No write-up, solution or notebook for Component 1 is in the repository yet (`notebooks/01_quadratic.ipynb` and `notebooks/02_local_minima.ipynb` do not exist). The plan (`docs/Project2_Plan.md`, Section 1) contains only a sketch, which is not counted as finished work here.
> Available to reuse: `src/models.py` already has `quadratic_loss`, `quadratic_grad`, `quadratic_error_ratio` and `double_well_loss` / `double_well_grad` for $L(a)=a^4-4a^2+a$; `src/gd.py` has the shared gradient descent function.

### 2.1 The geometric idea

> **PENDING (M1: T1.1, T1.2, T1.6).** Required by the guideline: relate the sign of $L'(a)$ to the downhill direction; explain $a_{n+1} = a_n - \eta L'(a_n)$ with $\eta>0$; explain why a large step can increase the loss even though it starts downhill. Planned figure: parabola + tangent line + one small and one large step.

### 2.2 The learning rate for $L(a) = c(a-a_*)^2 + d$

> **PENDING (M1: T1.3, T1.4, T1.6).** Required: derive the relation between successive errors $e_n = a_n - a_*$; investigate convergence, oscillation and divergence; illustrate the iterations graphically. Planned outputs: full derivation, classification table, zig-zag figure, $|e_n|$ vs $n$ on a log scale.
> Note for the author: Section 3.3 below already confirms the result $e_{n+1} = (1-2c\eta)e_n$ on real data (Table 2), so 2.2 can point to it.

### 2.3 Gradient descent vs solving $L'(a) = 0$ directly

> **PENDING (M1: T1.5, T1.6).** Required: compare the two methods; explain why iteration helps when $L'(a)=0$ is hard to solve.
> Note for the author: Section 3.2 shows a concrete case. The linear model can be solved directly; the exponential model's equation $L'(a)=0$ has no closed-form solution, and gradient descent only needs to evaluate $L'$ at a point.

### 2.4 A limitation: two local minima

> **PENDING (M2: T2.1–T2.4, T2.6).** Required: a function with two local minima of different heights (planned: $L(a)=a^4-4a^2+a$); the effect of the starting point; why gradient descent stays fixed at a differentiable local minimum; research on escaping a poor local minimum **or** on when a local minimum is sufficient, with citations.

---

## 3. Component 2 — Application: fitting two one-parameter models

### 3.1 Application, data and assumptions

#### Linear model $C(x) = a\,x$ — caffeine vs cup volume

- $x$: cup volume (ml); $C(x)$: caffeine (mg); $a$: caffeine concentration of the drink (mg/ml).
- **Why a line through the origin:** a 0 ml cup contains 0 mg of caffeine, and for the same drink made with the same recipe, doubling the volume doubles the caffeine.
- **Data** (`data/caffeine_by_size.csv`, `source_id = starbucks_uk_2026`): Starbucks Freshly Brewed Coffee (Pike Place), black. Caffeine from the Starbucks UK *Nutrition & Allergen Guide, Autumn 2026*; volumes from the Starbucks Australia brewed-coffee page.

**Table 1. Linear-model data.**

| Size | Volume (ml) | Caffeine (mg) | mg/ml |
|---|---:|---:|---:|
| Short | 237 | 131.7 | 0.556 |
| Tall | 354 | 209.8 | 0.593 |
| Grande | 473 | 254.6 | 0.538 |
| Venti | 591 | 324.2 | 0.549 |

- **Assumptions:** one drink, one recipe across sizes; the published values are accurate averages.
- **Why not espresso drinks:** lattes and Americanos get caffeine in whole espresso shots (for example the same caffeine for two different sizes), so a line through the origin would be the wrong model: in the same Starbucks UK guide, a skimmed-milk Latte Macchiato has 44.6 / 89.1 / 89.1 / 133.7 mg for Short / Tall / Grande / Venti. They were deliberately excluded (`docs/data_sources.md`).

![Caffeine by cup size](../figures/linear_data.png)
*Figure 1. Starbucks brewed coffee: caffeine against cup volume.*

#### Exponential model $y(t) = A\,e^{a t}$ — caffeine elimination

- $t$: time since the plasma concentration peaked (h); $y$: plasma caffeine (mg/L); $a<0$: elimination rate (1/h); $A>0$ fixed.
- **Why exponential:** the liver removes caffeine at a rate proportional to the amount present (first-order kinetics), $y' = a\,y$, whose solution is $y = A e^{at}$. Bonati et al. (1982) found that caffeine "exhibits dose-independent kinetics at the levels at which man normally takes" it, which is what a single rate constant $a$ assumes.
- **Data** (`data/caffeine_pk_healy1991.csv`): Healy et al. (1991), 200 mg oral caffeine, mean plasma concentration of 16 healthy non-smoking men, 0–48 h (placebo arm), digitised from the paper's figure by the PK-DB project (Grzegorzewski et al., 2021).
- **How $A$ is determined:** in the first 0.75 h the concentration rises while caffeine is absorbed; this is not exponential decay. We therefore fit only from the peak onward, shift time so the peak is $t=0$, and fix $A$ = the measured peak, **$A = 4.13$ mg/L at 0.75 h**. This leaves 14 points (peak included) from $t=0$ to $t=47.25$ h (`data/healy1991_elimination.csv`).
- The value 0.15 mg/L at the moment of dosing is caffeine left from the previous day: the profile is after the third daily 200 mg dose.

![Healy 1991 profile](../figures/exp_healy_profile.png)
*Figure 2. Plasma caffeine after a 200 mg oral dose (Healy et al., 1991). The shaded absorption phase is not fitted; the star marks $A$.*

**Linking the two models.** The caffeine in a cup, $D = a_{\text{lin}}\,x$, is the starting amount of the elimination curve. Concentration and amount decay at the same rate $a$, so we work with the amount in mg to match the units of the linear model (oral caffeine is almost completely absorbed).

### 3.2 Loss functions and derivatives

Both losses use squared errors in the **original** $y$-values, as the guideline requires.

**Linear model.**
$$L(a) = \frac1m\sum_{i=1}^m (a x_i - y_i)^2, \qquad L'(a) = \frac2m\sum_{i=1}^m x_i\,(a x_i - y_i).$$
Expanding the square shows that $L$ is a parabola:
$$L(a) = c\,(a - a_*)^2 + d,\qquad c = \frac1m\sum x_i^2,\quad a_* = \frac{\sum x_i y_i}{\sum x_i^2},\quad d = L(a_*).$$
So this model **can be solved directly**: $L'(a)=0 \iff a = a_*$. With our data $c = 188{,}623.8$ ml², $a_* = 0.553364$ mg/ml, $d = 63.21$ mg² (RMS error 7.95 mg).

**Exponential model.**
$$L(a) = \frac1m\sum_{i=1}^m \big(A e^{a t_i} - y_i\big)^2,
\qquad
L'(a) = \frac2m\sum_{i=1}^m \big(A e^{a t_i} - y_i\big)\,A\,t_i\,e^{a t_i},$$
by the chain rule, $\frac{d}{da}(Ae^{at_i}-y_i)^2 = 2(Ae^{at_i}-y_i)\cdot A t_i e^{a t_i}$.
Setting $L'(a)=0$ gives an equation that mixes many different exponentials $e^{a t_i}$ and $e^{2a t_i}$; it has **no closed-form solution**. Gradient descent only needs to *evaluate* $L'$ at a point.

**Checking the derivatives.** Both hand-derived $L'$ were compared with a central difference $\big(L(a+h)-L(a-h)\big)/2h$ at several points; they agree to at least 7 significant digits (notebooks 03 and 04).

**Shape of the exponential loss.** Unlike the linear case, $L$ is not a parabola (Figure 3):
- for $a>0$ the model $Ae^{at}$ explodes ($t$ reaches 47 h), so $L$ and $L'$ grow extremely fast: a steep **wall**;
- for very negative $a$ the model drops to 0 almost at once, $L$ approaches a constant and $L'(a)\to0$: a flat **plateau**.

Near the minimum, $L(a) \approx c_{\text{loc}}(a-a_*)^2 + d$ with $c_{\text{loc}} = L''(a_*)/2$. We find $L''(a_*) = 74.92$, so $c_{\text{loc}} = 37.46$ and the **local** threshold is $\eta < 1/c_{\text{loc}} \approx 0.0267$.

![Exponential loss landscape](../figures/exp_loss_landscape.png)
*Figure 3. Exponential-model loss (log scale) and its derivative: a plateau on the left, a wall on the right.*

### 3.3 Gradient descent: implementation and experiments

**Implementation.** `src/gd.py` implements $a_{n+1} = a_n - \eta L'(a_n)$ by hand (no optimisation library) and records the full history of $a_n$, $L(a_n)$ and $L'(a_n)$. It stops when $|L'(a_n)| < \varepsilon$ ("converged"), after a maximum number of steps ("max_iter"), or when $a_n$ becomes non-finite or larger than $10^8$ in size ("diverged"). `scipy.optimize` was used once, only to cross-check the exponential minimum; it gave the same $a_* = -0.143374$.

#### Linear model

**Prediction before running the code.** Because $x$ is in ml, $c = \text{mean}(x^2) \approx 1.9\times10^5$, so gradient descent can only converge for $\eta < 1/c \approx 5.30\times10^{-6}$. A "normal-looking" $\eta = 0.01$ must diverge.

**Experiment 1 — learning rates.** Start $a_0 = 0$, $\eta$ = fixed fractions of $1/c$.

**Table 2. Linear model: predicted vs observed error ratio $e_{n+1}/e_n$.**

| $\eta \cdot c$ | Predicted $1-2c\eta$ | Observed | Behaviour | Steps | Final $a$ |
|---:|---:|---:|---|---:|---:|
| 0.25 | 0.5 | 0.5 | monotone convergence | 30 | 0.553364 |
| 0.50 | 0.0 | 0.0 | reaches $a_*$ in one step | 1 | 0.553364 |
| 0.75 | −0.5 | −0.5 | oscillates, converges | 30 | 0.553364 |
| 1.00 | −1.0 | −1.0 | oscillates forever | 40 (max) | 0.000000 |
| 1.10 | −1.2 | −1.2 | diverges | 40 (max) | −812.76 |

The observed ratio equals $1-2c\eta$ exactly, so all five regimes appear on real data at exactly the predicted learning rates.

![Linear learning-rate regimes](../figures/linear_lr_regimes.png)
*Figure 4. Linear model: path of $a_n$ and excess loss $L(a_n)-L(a_*)$ vs iteration for five learning rates.*

![Linear zig-zag](../figures/linear_zigzag.png)
*Figure 5. "Standing on the loss curve": the first steps on the parabola for $\eta = 0.25/c$, $0.75/c$ and $1.1/c$.*

**Experiment 2 — rescaling $x$.** Measuring volume in units of 100 ml divides every $x_i$ by 100, so $c$ drops to 18.86 and the threshold rises to $1/c = 5.30\times10^{-2}$. With the same $\eta = 0.01$:
- $x$ in ml: diverged after 3 steps ($|a| \approx 3\times10^{10}$);
- $x$ in 100 ml: converged after 65 steps to $a = 55.3364$ mg per 100 ml $= 0.553364$ mg/ml.

Same physical answer, but the curvature of the loss depends on the units. This is why machine learning normalises its inputs.

**Experiment 3 — starting values.** With $\eta = 0.25/c$, starts $a_0 \in \{-1, 0, 0.3, 1, 3\}$ all converge to $a_* = 0.553364$ in 37–40 steps. There is only one minimum, and the error shrinks by the same factor every step, so a far start costs only a few extra steps (the count grows like $\log|e_0|$).

![Linear starting values](../figures/linear_starting_values.png)
*Figure 6. Linear model: excess loss vs iteration for five starting values.*

**Result.** Gradient descent ($\eta = 0.9/(2c)$, $a_0=0$, 16 steps) gives $a = 0.553364$ mg/ml, identical to the closed form.

![Linear fit](../figures/linear_fit.png)
*Figure 7. Fitted line $C = 0.553\,x$ with the USDA reference 0.40 mg/ml (dashed), and residuals.*

#### Exponential model

**Experiment 1 — learning rates** (start $a_0 = -0.05$, $\eta$ as fractions of the local threshold $1/c_{\text{loc}}$, at most 60 steps).

**Table 3. Exponential model: learning rates.**

| $\eta \cdot c_{\text{loc}}$ | $\eta$ | Steps | Final $a$ | Outcome |
|---:|---:|---:|---:|---|
| 0.25 | 0.0067 | 48 | −0.143374 | converged |
| 0.50 | 0.0133 | 13 | −0.143374 | converged |
| 0.90 | 0.0240 | 60 (max) | −0.143374 | still oscillating, nearly settled |
| 1.10 | 0.0294 | 60 (max) | −0.124 | 2-cycle between ≈ −0.178 and −0.124 |
| 1.50 | 0.0400 | 60 (max) | −0.148 | bounces irregularly |

- Below the local threshold gradient descent converges, oscillating around $a_*$ when $\eta > 1/(2c_{\text{loc}})$.
- Above it, it never settles. Unlike the quadratic case it does not run off to infinity: the wall on the right pushes the iterate back and the plateau on the left slows it down.
- Even the first step from $a_0=-0.05$ jumps far left, because $L'(-0.05) \approx 31$ is large: the curvature there is much bigger than at $a_*$. The quadratic analysis is a good guide **only locally**.

![Exponential learning-rate regimes](../figures/exp_lr_regimes.png)
*Figure 8. Exponential model: path of $a_n$ and excess loss for five learning rates.*

**Experiment 2 — starting values** (fixed $\eta = 0.5/c_{\text{loc}} \approx 0.0133$).

**Table 4. Exponential model: starting values.**

| $a_0$ | $L'(a_0)$ | $a_1$ after one step | Steps | Final $a$ | Reported |
|---:|---:|---:|---:|---:|---|
| 0.30 | $2.4\times10^{14}$ | $-3.2\times10^{12}$ | 1 | — | diverged |
| 0.05 | $1.6\times10^{4}$ | −207.7 | 1 | −207.7 | "converged" (**wrong**) |
| 0.00 | 322.7 | −4.31 | 629 | −0.143374 | converged |
| −0.13 | 1.16 | −0.146 | 4 | −0.143374 | converged |
| −0.50 | −3.22 | −0.457 | 12 | −0.143374 | converged |
| −2.00 | −0.71 | −1.99 | 97 | −0.143374 | converged |

- $a_0 = 0.3$ is on the wall: the first step throws $a$ to about $-3\times10^{12}$.
- $a_0 = 0.05$ lands deep on the plateau, where $|L'|$ is below the stopping tolerance. The stopping rule reports "converged" but the answer is completely wrong: a **false convergence**. A small gradient does not prove we are at the minimum; always check the loss value and plot the fit.
- $a_0 = 0$ and $a_0 = -2$ crawl across the plateau (hundreds or about a hundred steps).
- A start from domain knowledge, e.g. $a_0 = -\ln 2/5 \approx -0.14$ from a typical 5 h half-life, converges in a few steps.

![Exponential starting values](../figures/exp_starting_values.png)
*Figure 9. Exponential model: excess loss vs iteration for several starting values.*

**Result.** From $a_0 = -0.13$ with $\eta = 0.5/c_{\text{loc}}$, gradient descent reaches $a = -0.14337$ /h in 4 steps, with MSE $0.0062$ (mg/L)² (RMS error 0.079 mg/L).

![Exponential fit](../figures/exp_fit.png)
*Figure 10. Gradient-descent fit $y = 4.13\,e^{-0.143t}$ against the data, linear and log scale; the dashed line is a log-linear fit shown only for comparison.*

![Exponential residuals](../figures/exp_residuals.png)
*Figure 11. Residuals of the exponential fit.*

**Why not fit a line to $\log y$?** A straight line through $\log(y/A)$ gives $a = -0.1335$ /h (half-life 5.19 h). It minimises a *different* loss, errors in $\log y$, which weights the small late concentrations much more. We report it only for comparison; the guideline asks for squared errors in the original $y$.

### 3.4 Interpreting the results

**Linear model.** $a = 0.553$ mg/ml: about **55 mg of caffeine per 100 ml** of Starbucks brewed coffee. The USDA value for generic brewed coffee is 0.40 mg/ml, so "brewed coffee" is not one fixed concentration. The model gives Short 131.1, Tall 195.9, Grande 261.7 and Venti 327.0 mg (published: 131.7, 209.8, 254.6, 324.2 mg).

**Exponential model.** $a = -0.14337$ /h is the fractional elimination rate: each hour the body removes about $1-e^{a} \approx 13.4\%$ of the caffeine present.

**Half-life.** Look for the time $T$ after which the concentration has halved, starting from any time $t$:
$$A e^{a(t+T)} = \tfrac12 A e^{at} \;\Longrightarrow\; e^{aT} = \tfrac12 \;\Longrightarrow\; T = -\frac{\ln 2}{a} = \frac{\ln 2}{|a|}\quad(a<0).$$
$T$ depends neither on $A$ nor on $t$. With the fitted $a$: **$T = 4.83$ h**, compared with the published $4.8 \pm 1.1$ h for the same study (Healy et al., 1991). For comparison, DrugBank gives about 5 h for an average adult, and Blanchard & Sawers (1983) measured half-lives from 2.7 to 9.9 h in 10 healthy men.

**Application: the latest coffee before bed.** Caffeine left $t$ hours after the peak is $D e^{at}$. With a threshold $N$:
$$D e^{a t} < N \iff t > \frac{\ln(N/D)}{a},\qquad \text{latest coffee} = \text{bedtime} - \Big(t_{\text{peak}} + \frac{\ln(N/D)}{a}\Big).$$

**Choosing $N$ (assumption).** No source gives a "can sleep" threshold in mg. Gardiner et al. (2023) recommend drinking a typical coffee (107 mg) at least 8.8 h before bed. We take $N$ = what is left of 107 mg 8.8 h after drinking: $N = 107\,e^{a(8.8-0.75)} = 33.7$ mg. By construction, a 107 mg coffee then needs exactly 8.8 h.

**Table 5. Latest coffee for a 23:00 bedtime ($T = 4.83$ h, $N = 33.7$ mg).**

| Size | Volume (ml) | $D$ (mg) | Hours needed | Latest coffee |
|---|---:|---:|---:|---|
| Short | 237 | 131.1 | 10.2 | 12:47 |
| Tall | 354 | 195.9 | 13.0 | 09:59 |
| Grande | 473 | 261.7 | 15.0 | 07:58 |
| Venti | 591 | 327.0 | 16.6 | 06:24 |

![Bedtime](../figures/exp_bedtime.png)
*Figure 12. Caffeine in the body after one cup of each size, with the assumed threshold $N$.*

**Sensitivity.** The waiting times are long because $N \approx 34$ mg is strict. Table 6 shows how much the answer for a Tall coffee depends on $N$ and on the person's half-life.

**Table 6. Hours needed after a Tall coffee (195.9 mg).**

| Half-life (h) | $N = 20$ mg | $N = 33.7$ mg | $N = 50$ mg |
|---:|---:|---:|---:|
| 3.00 | 10.6 | 8.4 | 6.7 |
| 4.00 | 13.9 | 10.9 | 8.6 |
| 4.83 | 16.7 | 13.0 | 10.3 |
| 6.00 | 20.5 | 16.0 | 12.6 |
| 7.00 | 23.8 | 18.5 | 14.5 |

The answer moves by many hours across realistic values, so the model gives a rough guide, not a personal prescription.

> **PENDING (M3: T3.5).** The task assignment asks M3 to interpret these results in their own write-up with several scenarios. Tables 5–6 already cover cup size, $N$ and half-life; M3 should review and extend the text.

### 3.5 Comparing the two models

**Table 7. Linear vs exponential model.**

| | Linear $C = ax$ | Exponential $y = Ae^{at}$ |
|---|---|---|
| Shape of the loss | exact parabola | wall for $a>0$, plateau for $a \ll 0$, roughly parabolic only near $a_*$ |
| Solve $L'(a)=0$ directly? | yes, $a_* = \sum x_iy_i / \sum x_i^2$ | no closed form; iteration needed |
| Learning-rate threshold | exact, $\eta < 1/c$ everywhere | only local, $\eta < 2/L''(a_*) \approx 0.027$ |
| Effect of the starting value | none on the answer; a few extra steps | decisive: huge steps on the wall, stalling or false convergence on the plateau |
| Role of gradient descent | verifies a known answer | the only way we found the answer |

In the linear model, the theory of Component 1.2 predicts gradient descent's behaviour exactly, and the main practical trap is the scale of the data. In the exponential model, the same theory only holds near the minimum; a sensible starting value and a check of the final loss matter more than the learning rate.

> **PENDING (M5: T5.4).** Expand into a full discussion based on M4's final results once their sections (T4.7) are written; check that the wording matches Component 1.

### 3.6 Extension: other caffeine datasets

> **PENDING (M3: T3.6, optional).** Fit $a$ on the backup datasets (Perera 2011, Kaplan 1997) and compare half-lives with Healy 1991; optionally all 12 `Theoph` subjects for individual variation. The data files are in `data/`; no fit has been run yet. Note: the units of Perera 2011 and Kaplan 1997 are not stated in the files and still need checking in the papers.

---

## 4. Interactive demo

A browser demo is in `demo/index.html` (open the file in any browser; no installation). It lets the reader:
- pick drinks from a café-style menu (brewed coffee, cold brew, espresso drinks, matcha and chai lattes, hot chocolate) in four sizes and drag them onto a day timeline. Caffeine per drink is the published value from the Starbucks UK guide; brewed coffee also shows the linear-model value $0.553\,V$ beside it, and a "make your own" cup uses $D = s\,V$ with adjustable volume and strength. The remaining caffeine is the sum of the single-cup curves, since the equation $y' = ay$ is linear;
- set bedtime, half-life and the threshold $N$, and read off the caffeine left at bedtime, the time it falls below $N$, and when it is nearly gone;
- watch an illustrated bedroom change with the hour (awake or asleep depending on the caffeine level);
- step through gradient descent on the Healy 1991 data with adjustable $a_0$ and $\eta$, and send the learned $a$ back to the simulator.

All numbers in the demo are the fitted values above ($a_{\text{lin}} = 0.553$ mg/ml, $a = -0.14337$ /h, $t_{\text{peak}} = 0.75$ h, $N = 33.7$ mg).

> **PENDING (M5: T5.6).** Host the demo at a public link, make the QR code for the poster, and test it on a phone. Hosting depends on the data-licence decision in Section 6.

---

## 5. Limitations

- **Small linear dataset:** only 4 points from one chain and one drink. Caffeine values come from the UK guide and volumes from the Australian page. The ratio mg/ml is not constant (0.538–0.593), and Starbucks itself publishes wide ranges per size.
- **Mean curve, not one person:** Healy 1991 is the average of 16 men after repeated daily doses, digitised from a figure.
- **One exponential is an approximation:** the residuals show a systematic pattern (a fast drop just after the peak, a slow tail), and the absorption phase is excluded.
- **Individual variation:** half-lives ranged from 2.7 to 9.9 h among 10 healthy men (Blanchard & Sawers, 1983). The mean was 3.5 h in smokers vs 6.0 h in non-smokers (Parsons & Neims, 1978). DrugBank reports 15 h or more in late pregnancy, and one small study found the half-life rose from 4.0 to 9.0 h after a cycle of an oral contraceptive (Meyer et al., 1988; saliva, 12 women at the start).
- **The sleep threshold $N$ is an assumption** derived from Gardiner et al. (2023), not a measured value.
- **Before the peak** the amount is drawn as a straight ramp in the figures and demo, for illustration only.

This is a mathematics exercise, not medical advice.

---

## 6. Data licence and reproducibility

**Data licence.** The three caffeine concentration files (Healy 1991, Perera 2011, Kaplan 1997) are digitised by PK-DB and posted on FAIRDOMHub with "No licence" or "Licence not specified". This is acceptable for an internal class project as long as both the original paper and the PK-DB digitisation are cited.

> **PENDING (team decision, M3).** Before the repository or the demo is made public: ask the data owner (PK-DB, FAIRDOMHub study 631) for permission, **or** re-digitise the Healy 1991 figure ourselves (free on PMC, PMC245075), **or** keep the repository private. See `data/README.md` and `docs/data_sources.md` (Section 5).

**Reproducing the results.**
```bash
python3.12 -m venv .venv
.venv/bin/pip install -r requirements.txt
.venv/bin/python -m pytest -q
.venv/bin/jupyter lab      # run notebooks/03_linear_fit.ipynb and 04_exp_fit.ipynb
```
Code: `src/gd.py` (gradient descent), `src/models.py` (losses and hand-derived derivatives), `src/data.py` (data loading), `src/plot_style.py` (figures). Figures are written to `figures/`.

---

## 7. Conclusion

> **PENDING (M5, write last).** Needs Component 1. Points already supported by Component 2:
> - Gradient descent recovers $a = 0.553$ mg/ml (linear) and $a = -0.143$ /h, half-life 4.83 h (exponential), matching the closed form and the published half-life.
> - When the loss is a parabola, the learning-rate theory predicts behaviour exactly; when it is not, the theory holds only locally and the starting value can make gradient descent fail, including silently ("false convergence").
> - The bedtime answer depends strongly on assumptions ($N$, half-life), which is itself a result worth stating.

---

## 8. Statement on tools and contributions

> **PENDING (whole team).** List who wrote which section (M1–M5) and which software was used (Python, NumPy, pandas, Matplotlib, SciPy for one cross-check). Check the course policy on AI assistance and declare any use in data search, code or writing.

---

## References

**Data**
- Healy, D. P., Schoenle, J. R., Stotka, J., & Polk, R. E. (1991). Lack of interaction between lomefloxacin and caffeine in normal volunteers. *Antimicrobial Agents and Chemotherapy, 35*(4), 660–664. https://doi.org/10.1128/AAC.35.4.660 (PMC245075)
- Grzegorzewski, J., Brandhorst, J., Green, K., Eleftheriadou, D., Duport, Y., Barthorscht, F., Köller, A., Ke, D. Y. J., De Angelis, S., & König, M. (2021). PK-DB: pharmacokinetics database for individualized and stratified computational modeling. *Nucleic Acids Research, 49*(D1), D1358–D1364. https://doi.org/10.1093/nar/gkaa990. Caffeine curves from FAIRDOMHub study 631, https://fairdomhub.org/studies/631 (data file 2997: Healy 1991)
- Starbucks Coffee Company UK. *Nutrition & Allergen Guide, Autumn Beverages, September–November 2026* (version 17/08/26). https://www.starbucks.co.uk/sites/starbucks-uk-pwa/files/2026-08/AUT_26_UK_AllergenBook_CORE_BEVERAGE_v02.pdf
- Starbucks Coffee Australia. Brewed Coffee (product page, cup sizes). https://www.starbucks.com.au/product/brewed-coffee
- U.S. Department of Agriculture, Agricultural Research Service. FoodData Central: "Coffee, brewed" (FNDDS, fdcId 2710375) and "Beverages, coffee, brewed, prepared with tap water" (SR Legacy, fdcId 171890). https://fdc.nal.usda.gov

**Caffeine and sleep**
- Gardiner, C., Weakley, J., Burke, L. M., Roach, G. D., Sargent, C., Maniar, N., Townshend, A., & Halson, S. L. (2023). The effect of caffeine on subsequent sleep: a systematic review and meta-analysis. *Sleep Medicine Reviews, 69*, 101764. https://doi.org/10.1016/j.smrv.2023.101764
- Drake, C., Roehrs, T., Shambroom, J., & Roth, T. (2013). Caffeine effects on sleep taken 0, 3, or 6 hours before going to bed. *Journal of Clinical Sleep Medicine, 9*(11), 1195–1200. https://doi.org/10.5664/jcsm.3170
- Bonati, M., Latini, R., Galletti, F., Young, J. F., Tognoni, G., & Garattini, S. (1982). Caffeine disposition after oral doses. *Clinical Pharmacology & Therapeutics, 32*(1), 98–106. https://doi.org/10.1038/clpt.1982.132
- Blanchard, J., & Sawers, S. J. (1983). The absolute bioavailability of caffeine in man. *European Journal of Clinical Pharmacology, 24*(1), 93–98. https://doi.org/10.1007/BF00613933
- Parsons, W. D., & Neims, A. H. (1978). Effect of smoking on caffeine clearance. *Clinical Pharmacology & Therapeutics, 24*(1), 40–45. https://doi.org/10.1002/cpt197824140
- Meyer, F. P., Canzler, E., Giers, H., & Walther, H. (1988). Intra-individual comparison of the long term effect of Non-Ovlon on caffeine pharmacokinetics [in German]. *Zentralblatt für Gynäkologie, 110*(22), 1449–1454. PMID 2464882
- National Center for Biotechnology Information. PubChem Compound Summary for CID 2519, Caffeine, section "Biological Half-Life" (DrugBank entry). https://pubchem.ncbi.nlm.nih.gov/compound/2519

> **PENDING.** Add the sources for Component 1 (e.g. Goodfellow, Bengio & Courville, *Deep Learning*, 2016; Ruder, S., 2016, "An overview of gradient descent optimization algorithms", arXiv:1609.04747, if used by M2), the pharmacology background (T2.5), and software citations. Agree on one citation style (T5.1).

*Verification (2026-12-09):* every reference above was checked against the original record. Journal articles against their Europe PMC entry (title, authors, volume, pages, DOI, abstract), Gardiner 2023 against its open-access PDF, the Starbucks UK guide against the PDF at the URL given (values in Table 1 and the Latte Macchiato values match), the Starbucks Australia page and both USDA records against the live pages. Each claim in the text matches what its source states: Gardiner 2023's 107 mg / 8.8 h is in its abstract; Bonati 1982, Blanchard & Sawers 1983, Parsons & Neims 1978 and Meyer 1988 are cited only for what their abstracts state. The FAIRDOMHub page for the Healy 1991 data file did not respond during the check; its description comes from `data/README.md`.
