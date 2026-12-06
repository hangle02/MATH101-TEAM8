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
- **Mean curve:** Healy 1991 gives the average of 16 volunteers, digitized from a figure, after repeated daily dosing — not one person after a single cup.
- **Individual differences:** the caffeine half-life is commonly reported as about 3–7 hours. It is shorter in smokers and longer during pregnancy or with oral contraceptive use.
- **No standard "can sleep" threshold:** $N$ is our assumption. We will study how the result changes as $N$ and the half-life vary.

---

## 3. Data

| Model | Source | Notes |
|---|---|---|
Full source ranking and verification notes: [data_sources.md](data_sources.md). Per-file provenance: [../data/README.md](../data/README.md).

| Model | Dataset | File | Notes |
|---|---|---|---|
| Linear (main) | Starbucks UK, Freshly Brewed Coffee (Pike Place), 4 sizes: 237/354/473/591 ml → 131.7/209.8/254.6/324.2 mg | `data/caffeine_by_size.csv` | Only 4 points; quick check gives $a_* \approx 0.553$ mg/ml. USDA rows in the same file are proportional by construction (0.40 mg/ml) — reference only, not for fitting |
| **Exponential (main)** | **Healy et al. (1991)**: 200 mg oral caffeine, mean plasma concentration (mg/L), 0–48 h, healthy non-smoking men (placebo arm) | `data/caffeine_pk_healy1991.csv` | **Real caffeine.** Peak 4.13 mg/L at 0.75 h, 12 post-peak points with $y>0$. Published half-life 4.8 ± 1.1 h; quick check ≈ 5.2 h |
| Exponential (backup 1) | Perera et al. (2011): 100 mg oral, plasma, 0–24 h | `data/caffeine_pk_perera2011.csv` | Unit not stated (mg/L assumed); quick check half-life ≈ 6.3 h |
| Exponential (backup 2) | Kaplan et al. (1997): 250 mg and 500 mg oral, plasma, 0–8 h | `data/caffeine_pk_kaplan1997.csv` | Unit not stated; short window; quick check half-life ≈ 4 h |
| Exponential (backup 3) | R built-in `Theoph` (theophylline, 12 subjects) | `data/theoph.csv` | Not caffeine; Subject 1 half-life ≈ 14 h. Useful for practising the code |

**Healy 1991 citation:** Healy, D. P., Schoenle, J. R., Stotka, J., & Polk, R. E. (1991). Lack of interaction between lomefloxacin and caffeine in normal volunteers. *Antimicrobial Agents and Chemotherapy, 35*(4), 660–664. https://doi.org/10.1128/AAC.35.4.660 (free full text: PMC245075). The mean curve was digitized by the PK-DB project (FAIRDOMHub data file 2997); cite both.

**Healy 1991 specifics for our fit:**
- Fit only $t \ge 0.75$ h; shift time so the peak is $t = 0$; fix $A = 4.13$ mg/L.
- The profile is after the **third daily** 200 mg dose, so concentration at the time of dosing is 0.15 mg/L (left over). The decay after the peak is still the elimination we model.
- The last point (48 h) is 0.0 mg/L; keeping it in the MSE is fine since the loss uses original $y$.
- Link to bedtime: the study dose (200 mg) is close to a Tall brewed coffee (209.8 mg), so the curve can be read directly as "one Tall coffee".

**Sleep-threshold sources (for choosing $N$):** Gardiner et al. (2023, *Sleep Medicine Reviews* 69:101764) recommend drinking a typical coffee (107 mg) at least 8.8 h before bed; Drake et al. (2013, *J Clin Sleep Med* 9(11):1195–1200) found 400 mg taken 6 h before bed still reduced sleep by more than 1 h. Neither gives a threshold in mg, so $N$ is an assumption derived from them (e.g. $107 \cdot 2^{-8.8/5} \approx 32$ mg for a 5 h half-life).

**Note on the data license:** the FAIRDOMHub files are marked "No license" / "License Not Specified". This is acceptable for an internal class project; we always cite both the original paper and the PK-DB digitization.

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
- **Comparing studies:** fit $a$ on Healy 1991, Perera 2011 and Kaplan 1997 and compare the half-lives (≈ 4–6 h); optionally fit all 12 `Theoph` subjects to show individual variation.
