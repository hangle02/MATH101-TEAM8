# How long does your coffee stay in your body?

**Project 2 — How does a computer learn? Gradient descent · MATH101 Team 8**

## Story

Students often drink coffee in the afternoon to study, then lie awake at night. We want to answer two questions:

1. How **much more** caffeine does a **bigger** cup contain?
2. How **long does caffeine stay** in the body, and what is the **latest time** to stop drinking coffee so we can still sleep at night?

Both questions are answered by letting the computer **"learn" a parameter $a$ from data** using gradient descent.

```
cup-size data   ──GD──► a₁ (mg/ml)   ──► caffeine in your cup = D
blood data      ──GD──► a₂ (1/hour)  ──► half-life = ln2 / |a₂|
                                          │
                        D·e^(a₂·t) < threshold ?  ──►  "drink before what time to sleep tonight"
```

---

## 1. Linear model: caffeine is proportional to cup volume

**Model:** $C(x) = a x$

- $x$: drink volume (ml).
- $C(x)$: amount of caffeine (mg).
- $a$: caffeine concentration of the drink (mg/ml).

**Why through the origin:** a 0 ml cup contains 0 mg of caffeine. For the same drink made with the same recipe, doubling the volume doubles the caffeine.

**Loss and derivative:**
$$L(a) = \frac{1}{m}\sum_{i=1}^{m}(a x_i - y_i)^2, \qquad L'(a) = \frac{2}{m}\sum_{i=1}^{m} x_i(a x_i - y_i).$$

$L$ is a parabola $c(a-a_*)^2 + d$ with $c = \frac1m\sum x_i^2$ and $a_* = \dfrac{\sum x_i y_i}{\sum x_i^2}$. Therefore:
- This model **can be solved directly**. Gradient descent is used to **verify** that result.
- Using Section 1.2 of the math component, we **predict the learning-rate threshold** $\eta < 1/c$ in advance, then run the code to confirm the convergence, oscillation and divergence regimes.

**Assumptions:** same type of drink (brewed coffee) and same recipe; published caffeine values are accurate.

**Limitations:** actual caffeine content varies with beans, roast and brewing method. Larger sizes sometimes add extra espresso shots, so they are not exactly proportional. Vietnamese coffee chains usually do not publish caffeine content.

---

## 2. Exponential model: caffeine elimination from the body

**Model:** $y(t) = A e^{a t}$, with $a < 0$

- $t$: time since blood concentration peaked (hours).
- $y(t)$: blood concentration (mg/L).
- $A$: peak concentration, **taken directly from the data** and held fixed.
- $a$: elimination rate (1/hour).

**Why exponential:** the liver eliminates caffeine at a rate **proportional** to the amount present (first-order kinetics). The more there is, the faster it is removed, i.e. $y' = a y$, whose solution is $y = Ae^{at}$.

**Loss and derivative:**
$$L(a) = \frac{1}{m}\sum_{i=1}^{m}\left(A e^{a t_i} - y_i\right)^2, \qquad L'(a) = \frac{2}{m}\sum_{i=1}^{m}\left(A e^{a t_i} - y_i\right) A\, t_i\, e^{a t_i}.$$

The equation $L'(a) = 0$ **has no closed-form solution**, so gradient descent is a **necessary tool** for finding $a$. The loss is computed on the **original concentrations**, not by taking logarithms and fitting a line, since that minimizes a different loss (as the guideline notes).

**Half-life:**
$$A e^{a t_{1/2}} = \tfrac12 A \;\Longrightarrow\; t_{1/2} = \frac{\ln 2}{|a|}.$$

**Applying it to bedtime:** the caffeine remaining in the body is $D e^{a t}$. Concentration and amount decay with the same rate $a$, so we work with the amount (mg) to match the units of the linear model. $D$ is the caffeine in the cup, taken from the linear model. Oral caffeine is almost completely absorbed. For a threshold $N$ (mg) chosen by the team:
$$D e^{a t} < N \;\Longleftrightarrow\; t > \frac{\ln(N/D)}{a}.$$

**Assumptions:**
- Only the elimination phase is considered, from the peak onward.
- The elimination rate is constant over time.
- A single cup only (no accumulation from multiple cups).

**Limitations:**
- **Absorption phase:** in the first 30–60 minutes the concentration rises and does not follow exponential decay. This part is excluded from the fit.
- **Two decay phases:** right after the peak, concentration may drop faster while the drug spreads from blood into tissues. We will plot residuals to check this and compare with a fit on the final phase only.
- **Individual differences:** the caffeine half-life is commonly reported as about 3–7 hours. It is shorter in smokers and longer during pregnancy or with oral contraceptive use.
- **No standard "can sleep" threshold:** $N$ is our assumption. We will study how the result changes as $N$ and the half-life vary.

---

## 3. Data

| Model | Source | Notes |
|---|---|---|
| Linear | Caffeine content by cup size published by coffee chains; supplemented by public databases (e.g. USDA FoodData Central) | Fix one type of drink; record the source of every data point |
| Exponential (main) | R built-in dataset `Theoph`: 12 subjects given oral theophylline, blood concentration (mg/L) measured at 11 time points over about 25 hours | Theophylline is a methylxanthine, the same family as caffeine. Used for the gradient descent fit; conclusions about caffeine are cross-checked with the literature half-life |
| Exponential (upgrade) | A caffeine pharmacokinetics paper with a concentration–time table or figure, digitized with WebPlotDigitizer | If a suitable source is found |
| Exponential (fallback) | Simulated data from the literature caffeine half-life, with added noise | **Clearly labeled as simulated** |

---

## 4. Goals and expected results

1. **Implement gradient descent** for both models (Python: NumPy + Matplotlib).
2. **Learning-rate experiments:** below, near, and above the threshold. Plot **loss vs iteration**.
3. **Starting-value experiments $a_0$:** especially for the exponential model, where the gradient can be very large when $a_0$ is far from the solution because of $e^{at}$.
4. **Fitted curves over the data** for both models.
5. **Interpretation:** $a_1$ (mg/ml), $a_2$ (1/hour), half-life, and the latest coffee time for each threshold scenario.
6. **Comparing the two models:** which one can be solved directly, which one is more sensitive to $\eta$ and $a_0$, and why.
7. **Interactive demo** (QR code on the poster): choose cup size and drinking time to see the remaining-caffeine curve and a suitable bedtime; plus controls for $\eta$, $a_0$ to watch gradient descent step by step.

## 5. Extensions (if time permits)

- **Two cups a day:** the remaining caffeine is the sum of two time-shifted exponential curves.
- **Comparing individuals:** fit $a$ for all 12 subjects in `Theoph` to see how much the half-life varies.
