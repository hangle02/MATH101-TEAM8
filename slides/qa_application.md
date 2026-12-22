# Q&A preparation: application decisions

**Audience:** the team, preparing for the instructor's questions on the application, the step size and the modelling decisions.
**How to use it:** each question has a **short answer** (two or three sentences, the thing to say first) and **backup** (numbers and reasons to give if the instructor pushes further). All numbers are from `report/main.tex` (Section 2) and notebooks 03–04.

The general pattern for a good answer: **what we chose → why → what we checked → what its limit is.** The rubric rewards recognising limitations, so do not be afraid to end with "this is an assumption".

---

## A. Step size (learning rate η)

### A1. Why did you choose this step size for the final fit?

**Short answer.** We did not guess it. For the cup, the loss is exactly a parabola c(a − a*)² + d, so we know convergence needs η < 1/c and the fastest choice is η = 1/(2c). We used 0.9/(2c), just under that best value. For the body loss we used the same rule near the minimum, with c replaced by L″(a*)/2, and took η = 1/(2·c_loc) ≈ 0.0133, half the local limit of 0.0267.

**Backup.**
- Each step multiplies the error by r = 1 − 2cη. With r = 0 (η = 1/(2c)) one step lands exactly on a*; with r close to 0 convergence is very fast.
- Linear fit: η = 0.9/(2c), so r = 0.1. From a₀ = 0 it took 16 steps, monotone, no zigzag, and ended at 0.553364 mg/ml, the same as the closed form.
- Exponential fit: c_loc = L″(a*)/2 = 37.46, so the local limit is 1/c_loc ≈ 0.0267, and η = 0.5/c_loc ≈ 0.0133 gives r ≈ 0 near the minimum. From a₀ = −0.13 it took 4 steps.
- We chose a value with a safety margin (a factor 2 below the limit), because the parabola is only an approximation for the body loss.

### A1b. Why these particular values, 0.01, 0.04, 0.06 (and 0.0265, 0.053)?

**Short answer.** We did not pick them first. We computed c = 18.86 from the data, which gives two boundaries: 1/(2c) = 0.0265, where r = 0, and 1/c = 0.053, where r = −1. Those two boundaries split η into the regimes of the theory, and we picked one value inside each regime to check the prediction:

| η | where it sits | r = 1 − 2cη | predicted, and seen |
|---|---|---|---|
| 0.01 | below 0.0265 | +0.62 | slides in, no zigzag |
| 0.0265 | exactly 1/(2c) | 0 | lands on a* in one step |
| 0.04 | between 0.0265 and 0.053 | −0.51 | zigzags but converges |
| 0.053 | exactly 1/c | −1 | bounces between two values forever |
| 0.06 | above 0.053 | −1.26 | zigzags outward, diverges |

0.01, 0.04 and 0.06 are round numbers that sit clearly inside each regime, not too close to a boundary, so the difference is easy to see in about 12 steps. The two boundary values test the special cases r = 0 and r = −1 exactly.

For the exponential model we did the same thing, with fractions of the local limit 0.0267: 0.25, 0.5, 0.9, 1.1 and 1.5 times the limit, so the values sit below, near and above it.

### A2. But to compute 1/c for the exponential model you need a*, which is what you are looking for. Isn't that circular?

**Short answer.** Yes, and that is a fair point. For the exponential model we found a* first with a small, cautious η, then used L″(a*) to explain afterwards which learning rates work and why. In practice you would try a few η values and watch the loss: if it goes up, the step is too big, so you halve it.

**Backup.**
- For the linear model there is no circularity: c = mean of x², known from the data alone before running anything.
- The local analysis explains the behaviour in Table "explr": 0.25 and 0.5 of the limit converge, 0.9 still oscillates after 60 steps, and 1.1 falls into a 2-cycle between about −0.178 and −0.124.
- The demo lets the user set η as a multiple of 1/c, so it shows the same idea.

### A3. What happens if the step is too big? Too small?

**Short answer.**
- *Too big (η > 1/c):* the step goes in the right direction but overshoots, the loss goes up, and the guesses zigzag outward. With η = 0.06 the cup model diverged and even produced a negative concentration.
- *Too small:* it is safe but slow. With η = 0.01 it took 17 steps instead of 1.

**Backup.**
- The five behaviours appeared exactly at the predicted η: 0.01 converges monotonically (r = +0.62), 0.0265 gets there in one step (r = 0), 0.04 zigzags in (r = −0.51), 0.053 bounces forever between 30 and 80.67 (r = −1), and 0.06 diverges (r = −1.26). Measured ratios matched 1 − 2cη to four decimals.
- One step with η = 0.06 from a₀ = 30 lands at 87.35 and raises the loss from 12,172 to 19,393 mg². This is the guideline's point that a downhill direction can still increase the loss.

### A4. Why does the learning rate limit depend on the units?

**Short answer.** c is the mean of x², so it depends on the units of x. In millilitres c ≈ 188,624 and the limit is about 5.3 × 10⁻⁶, so a "normal" η = 0.01 explodes in 3 steps. In units of 100 ml, c = 18.86 and the limit is 0.053. The answer is the same in both, 0.553 mg/ml. That is why machine learning rescales (normalises) the inputs.

**Backup.** η has units too: L is in mg² and a in mg/ml, so η is in (mg/ml)²/mg² = 1/ml². That is why η and 1/c must have the same units.

### A5. Why does the exponential model not blow up when η is above the limit, unlike the linear one?

**Short answer.** The limit 2/L″(a*) is only local. Far from a*, the loss has a steep wall for a > 0 that pushes the guess back, and a flat plateau for very negative a that slows it down. So above the limit it bounces around irregularly instead of running off to infinity.

---

## B. Starting value and stopping rule

### B1. How did you choose the starting value?

**Short answer.**
- *Cup model:* any start works, because there is one minimum and the error shrinks by the same factor every step. Five starts from −1 to 3 all reached the same answer in 37–40 steps.
- *Body model:* the start matters a lot. We used domain knowledge: a typical caffeine half-life is about 5 hours, so a₀ = −ln 2 / 5 ≈ −0.14. We started at −0.13, and it converged in 4 steps.

**Backup** (η = 0.0133 fixed):
| a₀ | what happened |
|---|---|
| 0.3 | on the wall, L′ ≈ 2.4 × 10¹⁴, first step to −3 × 10¹², diverged |
| 0.05 | first step to −208 on the plateau, \|L′\| tiny, reported "converged": **false convergence** |
| 0 | crawled over the plateau, 629 steps |
| −0.13 | 4 steps |
| −0.5 | 12 steps |
| −2 | 97 steps |

The guideline also allows using a log fit to pick a₀. That gives −0.134, which is just as good.

### B2. How do you know it has converged?

**Short answer.** The code stops when |L′(a_n)| is below a small tolerance (10⁻¹⁰ for the cup, 10⁻¹² for the body), or after a maximum number of steps (1000 and 10 000), or if a_n blows up (|a_n| > 10⁸ or inf). But the a₀ = 0.05 case shows that a small derivative does not prove a minimum, so we also check the final loss, compare with the closed form (cup) or with `scipy.optimize` (body), and look at the fitted curve.

---

## C. Choice of models

### C1. Why a line through the origin for caffeine against cup size?

**Short answer.** An empty cup has 0 mg of caffeine, and for one recipe twice the volume means twice the caffeine. An intercept would mean caffeine in an empty cup, which is not physical, and the project allows only one parameter.

**Backup.** The four sizes give 0.556, 0.593, 0.538 and 0.549 mg/ml, so the ratio is almost constant. The Tall is a little high, which is why its residual is the largest (predicted 196 mg, published 210 mg).

### C2. Why only brewed coffee, not lattes or espresso?

**Short answer.** Espresso drinks get their caffeine in whole shots, not in proportion to volume. In the same Starbucks guide a latte macchiato has 44.6, 89.1, 89.1 and 133.7 mg for the four sizes: the two middle sizes are equal, so a line through the origin would be wrong.

### C3. Why Starbucks data and not a standard database like USDA?

**Short answer.** We needed several sizes of the *same* drink with published caffeine values. The USDA values for different serving sizes are computed from one value per 100 g, so they are proportional by construction and would test nothing. We keep USDA (0.40 mg/ml) only as a reference: it shows that "brewed coffee" has no single concentration.

### C4. Why an exponential model for the body?

**Short answer.** The liver removes caffeine at a rate proportional to the amount present, so y′ = a·y, and the solution is y = A·e^(a·t). At normal doses caffeine's elimination does not depend on the dose (Bonati 1982), which is what a single constant a assumes.

**Backup.** It is an approximation. The residuals show the data fall faster than the model just after the peak and more slowly in the tail. A two-compartment model (two exponentials) would fit better, but it has more parameters.

### C5. Why fit only after the peak? How did you choose A?

**Short answer.** For the first 0.75 h the level *rises* while caffeine is absorbed, which is not decay. So we fit only from the peak, shift time so the peak is t = 0, and then A is simply the level at t = 0: the measured peak, 4.13 mg/L.

**Backup.**
- Sensitivity: A ± 5% gives a half-life of 4.42–5.30 h, and ±10% gives 4.05–5.81 h. That is inside the published 4.8 ± 1.1 h.
- The loss is lowest at the measured peak: MSE 0.0062 at A = 4.13 against 0.026 at A = 4.34. This supports the choice.

### C6. Why the Healy 1991 data?

**Short answer.** It measures caffeine itself (not a related drug) after a known oral dose of 200 mg. It follows the blood level for 48 hours, so the whole decay is covered (14 points after the peak). It also publishes a half-life, 4.8 ± 1.1 h, that we can check our answer against. The numbers come from the PK-DB database, which digitised the paper's figure.

### C7. Why not fit a straight line to log(y)? It is easier.

**Short answer.** That minimises the squared error in log(y), which is a different loss. It gives a lot of weight to the tiny late concentrations. The project asks for squared error on the original y, so we use the log fit only for comparison: it gives a = −0.1335 (half-life 5.19 h) against our −0.1434 (4.83 h).

### C8. Why mean squared error and not, say, absolute error?

**Short answer.** The project specifies it. It is also differentiable everywhere, so L′(a) exists and we can derive it by hand. For the cup it makes the loss an exact parabola, so the learning-rate theory applies exactly. Absolute error has a corner where the derivative does not exist.

### C9. Why only one parameter? Wouldn't fitting A and a together be better?

**Short answer.** The project requires one adjustable parameter, so the loss is a function of one variable and the Calculus 1 analysis applies. Learning A and a together is our main extension: the derivative becomes a gradient with two partial derivatives, which is how real machine learning works.

---

## D. Linking the models and the bedtime answer

### D1. The cup model gives mg, the body model gives mg/L. How can you combine them?

**Short answer.** Concentration and the amount in the body decay at the same rate a_exp, because the amount is the concentration times a fixed body volume. So we use the learned a_exp with the dose D = a_lin·x in mg as the starting amount. (a_lin and a_exp are the parameters of the two different models.) Oral caffeine is almost completely absorbed (Blanchard & Sawers 1983).

**Backup.** We assume the whole dose is in the body at the peak and ignore elimination during the 0.75 h of absorption. That is at most about 10% of the dose, and it makes our waiting times slightly too long. So the error is on the safe side.

### D2. Where does N ≈ 34 mg come from?

**Short answer.** No source gives a "can sleep" level in mg, so this is an assumption. Gardiner et al. 2023 recommend having a typical coffee (107 mg) at least 8.8 hours before bed. We take N to be what is left of 107 mg after 8.8 hours with our rate: N = 107·e^(a·(8.8 − 0.75)) = 33.7 mg.

### D3. How sensitive is the answer?

**Short answer.** Very sensitive, so it is a rough guide.

| Tall coffee | waiting time |
|---|---|
| our values (half-life 4.83 h, N = 33.7 mg) | 13 h |
| half-life 3 h, N = 50 mg | 6.7 h |
| half-life 7 h, N = 20 mg | 23.8 h |

Real half-lives range from 2.7 to 9.9 h between people. The model shows the method; it is not medical advice.

### D4. Derive the waiting time.

The amount left t hours after the peak is D·e^(a_exp·t), with D = a_lin·x. Then D·e^(a_exp·t) < N ⟺ a_exp·t < ln(N/D) ⟺ t > ln(N/D)/a_exp. The inequality flips because a_exp < 0. Adding the absorption time gives the total wait t_p + ln(D/N)/|a_exp|.

Example, Tall: 0.75 + ln(196/33.7)/0.1434 = 0.75 + 12.3 ≈ 13.0 h, so 15:00 + 13 h ≈ 04:00.

---

## E. Comparing the two models

### E1. What was different between the two models?

**Short answer.**
- *Cup:* the loss is an exact parabola. We can solve L′ = 0 directly, the limit η < 1/c holds everywhere, and the start barely matters. The trap is the units.
- *Body:* there is no formula, so gradient descent was the only way to get the answer. The learning-rate limit is only local, and the trap is the starting value and the stopping rule.

### E2. Then why use gradient descent for the cup at all?

**Short answer.** It checks the code and the theory against a known answer: the five predicted behaviours appeared exactly. Once we trusted the code, we used it on the body model, where no formula exists.

### E3. Does your application have the local-minimum problem from Section 1.4?

**Short answer.** No. Both losses have one minimum, and the guideline says the application does not need to show it. Our body loss shows a different failure: false convergence on the flat plateau. That is why we studied two minima on a separate test function.

---

## If you do not know

Say what you would check: "We did not test that. We would expect … because …, and we could check it by …". The rubric explicitly gives credit for an honest, reasoned answer.

### Are the two a's the same number?

**Short answer.** No. Each model has its own single parameter, and the guideline calls both "a". The cup model's a_lin = 0.553 mg/ml is a concentration; the body model's a_exp = −0.1434 h⁻¹ is an elimination rate. They are learned separately, from different data, with different units. They only meet in the bedtime formula: D = a_lin·x gives the dose, and D·e^(a_exp·t) gives what is left.
