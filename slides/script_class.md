# Presentation script: class presentation (slides)

**Audience:** instructor and classmates who know Calculus 1 but have not read our report.
**Based on:** `report/short.tex` (same structure: Introduction, 1 Mathematical model and analysis, 2 Application, 3 Discussion).
**Time:** 8–10 minutes of talk (about 1,450 spoken words at roughly 150 words a minute; rehearse with a timer and if you run over, shorten slide 7 (solve L′ = 0) or skip slide 15 (demo)), then 3 minutes of Q&A.
**Speakers:** **Le Thu Hang** opens and presents the application and discussion; **Ta Thi Thao** presents the mathematical model and theory. The talk switches speaker only twice: Hang → Thao → Hang.

Each part starts with a **slide suggestion**: a title, what to show, and the figure file from `figures/`. Thao's part follows the guideline's own framing: first what "learning" means and why we need a loss, then the guiding question *how can derivatives improve a prediction, and when might the process fail?* The slides are not made yet, so treat these as a plan. Text in *[brackets]* is an action, not something to say.

| Slides | Part | Report section | Speaker | Time |
|---|---|---|---|---|
| 1–2 | Opening and the question | Introduction | Hang | 0:45 |
| 3–8 | Mathematical model and analysis | 1.1–1.4 | Thao | 5:00 |
| 9–15 | Application | 2.1–2.5 | Hang | 3:30 |
| 16–17 | Discussion, demo, questions | 3 | Hang | 0:40 |
| | **Total** | | | **9:55** |

---

## Opening (Hang, ~0:45)

> **Slide 1. Title.** "How does a computer learn? Gradient descent. Applied to: how long does your coffee stay in your body?" Team 8, names.
>
> **Slide 2. The question.** A clock: coffee at 15:00, bed at 23:00, a question mark. Below it: "two unknown numbers: caffeine in the cup, speed of removal".

Good morning. We are Team 8, and our project is Project 2: how does a computer learn?

*[Slide 2]*

Here is our question. It is 15:00, you buy a medium coffee, and you want to sleep at 23:00. Will the caffeine still keep you awake? To answer, we need two numbers that nobody prints on the cup: how much caffeine is in it, and how fast the body removes it. A computer can learn both from published data. Thao will first explain how, and then I will come back to the coffee.

---

## 1. Mathematical model and analysis (Thao, ~5:00)

### What does it mean for a computer to learn? (~0:50)

> **Slide 3. How does a computer learn?** Top: the guiding question "How can derivatives improve a prediction, and when might the process fail?" Middle: a small example table: guess a = 0.4 mg/ml predicts a Tall (354 ml) has 142 mg, the data say 210 mg, miss 68 mg. Bottom: the loss formula L(a) = (1/m) Σ (f_a(x_i) − y_i)², read as "average squared miss".

Thank you, Hang. Before any formulas: what does it mean for a computer to learn?

A model is a formula with an adjustable number a, for example caffeine = a × cup volume. The computer starts with a guess for a, compares the predictions with real data, and adjusts the guess to make them better. That adjusting is the learning.

*[Point to the example.]*

Suppose the computer guesses a = 0.4 mg per ml. It predicts that a Tall of 354 ml has about 142 mg of caffeine, but the measured value is 210 mg, so the guess misses by 68 mg. To judge a guess on all the data, we square each miss, so misses above and below both count, and average them. This is the **loss** L(a): large for a poor guess, small for a good one. Learning means **finding the a where the loss is smallest**.

So the question becomes: how can derivatives improve the guess, and when might this fail?

### 1.1 The geometric idea (~1:00)

> **Slide 4. Learning = walking downhill.** The graph of the loss against a, with tangent lines and steps (figure `quadratic_geometric_idea.png`, example L(a) = 2(a − 3)² + 1), and the update rule in a box.

Plotting the loss against a gives a valley with the best a at the bottom. But the computer cannot see the whole graph. Like a hiker in fog, it only feels the slope under its feet: the derivative L′(a).

*[Point to the tangent lines.]*

L′(a) is the slope of the tangent line. If it is positive, the graph rises to the right, so downhill is to the left; if it is negative, downhill is to the right. So downhill always has the sign of −L′, and the computer repeats

**a_{n+1} = a_n − η·L′(a_n)**, with η > 0, the learning rate.

The step always points downhill. It is long where the graph is steep and shrinks near the bottom, where the slope goes to zero. If L′ = 0, the guess stops moving.

### Why a large step can increase the loss (~0:40)

> **Slide 5. Downhill is not enough.** The formula L(a_{n+1}) − L(a_n) = −η·L′(a_n)²·(1 − cη) and the figure `quadratic_small_vs_large_step.png`.

But a step that starts downhill can still end higher. The tangent line only describes the graph near a_n, so a long step can cross the bottom and land on the other side. For a parabola L(a) = c(a − a*)² + d this is exact: the change in loss is −η·L′²·(1 − cη), so the loss goes up as soon as η > 1/c. In our example, from loss 19, η = 0.1 brings it down to 7.5, but η = 0.6 pushes it up to 36.

### 1.2 Learning-rate analysis (~1:20)

> **Slide 6. The learning rate, exactly.** The derivation e_{n+1} = (1 − 2cη)·e_n, the five-row table of regimes (report Table 1), and the figure `quadratic_zigzag.png`.

Now follow a whole run. Let e_n = a_n − a* be the error. For the parabola, L′(a_n) = 2c·e_n. Put that into the update and subtract a* from both sides:

**e_{n+1} = (1 − 2cη)·e_n**, so e_n = rⁿ·e_0 with r = 1 − 2cη.

The error goes to zero exactly when |r| < 1, which gives **0 < η < 1/c**.

*[Point to the table, row by row.]*

The value of r gives five behaviours:
- r between 0 and 1: the guesses slide in from one side.
- r = 0: one step lands exactly on the answer.
- r between −1 and 0: they zigzag in.
- r = −1: they bounce forever.
- r below −1: they diverge.

Speed depends on |r|, not on η itself. η = 0.1 and η = 0.4 both need 21 steps here, so bigger steps are not always faster.

### 1.3 Gradient descent versus solving L′(a) = 0 (~0:40)

> **Slide 7. Why not just solve L′(a) = 0?** Two columns. Left: L = c(a − a*)² + d, solve directly. Right: L = a² + e^a, L′ = 2a + e^a = 0 has no elementary solution, gradient descent gives −0.3517 in 77 steps.

At a minimum L′ = 0. When algebra can solve that, we get the exact answer at once, with no learning rate. For a parabola it can. But for L(a) = a² + e^a, the equation 2a + e^a = 0 has no solution in elementary functions, while gradient descent only evaluates the derivative and reaches −0.3517 to eight decimals in 77 steps. Near any minimum a smooth loss looks like a parabola with c = L″(a*)/2, so our rule still holds locally, as η < 2/L″(a*). This is why machine learning uses iteration.

### 1.4 A limitation: two local minima (~0:50)

> **Slide 8. The wrong valley.** L(a) = (a² − 1)² + ½a + 1, with the figure `local_minima_two_starts.png`. Bullet: 53% of starts reach the global minimum; 5 random restarts → about 98%.

The derivative points downhill locally, not towards the deepest valley. We built a loss with two valleys of different heights; the intermediate value theorem and the second-derivative test show two minima and one maximum.

*[Point to the paths.]*

With η = 0.05, starts left of the maximum reach the global minimum, and starts to the right end in the worse one, with a loss curve that flattens just like a success. The computer stays there because at any critical point L′ = 0, so a_{n+1} = a_n: it has no information about the other valley. One fix is **random restarts**. About 53% of starts succeed, so five starts succeed with probability 1 − 0.47⁵ ≈ 98%.

Now Hang will show how this works on real coffee data.

---

## 2. Application (Hang, ~3:30)

### 2.1 Application, data and assumptions (~0:50)

> **Slide 9. Two models, one parameter each.** Left: C = a·x, Starbucks brewed coffee, 4 sizes. Right: y = A·e^(a·t), Healy et al. 1991, with the figure `exp_healy_profile.png`. Bottom: the chain cup → D = a·x → D·e^(a·t) < N?

The first model is **C = a·x**, with a the concentration in mg/ml. It goes through the origin because an empty cup has no caffeine, and for one recipe twice the volume gives twice the caffeine. Data: four sizes of Starbucks brewed coffee; espresso drinks are excluded because their caffeine comes in whole shots.

The second model is **y = A·e^(a·t)** for the blood level after the peak, because the body removes caffeine at a rate proportional to the amount present. Data: the average of 16 healthy men after 200 mg (Healy et al. 1991). The level rises for the first 0.75 hours, so we fit only from the peak, start the clock there, and fix A at the measured peak, 4.13 mg/L.

### 2.2–2.3 Gradient descent on the cup model (~0:50)

> **Slide 10. Cup model: theory meets data.** L(a) = c(a − a*)² + d with c = mean of x², the figure `linear_theory_zigzag.png`, and the small table η = 0.01 / 0.0265 / 0.04 / 0.053 / 0.06 → predicted and measured r.

We derived both derivatives by hand and checked them numerically. The cup loss is exactly Thao's parabola, with c the mean of x², so we could predict every run in advance.

One surprise was the units. In millilitres c is about 188,000, so even η = 0.01 explodes in three steps. Measuring in units of 100 ml gives c = 18.86, with boundaries at 0.0265 and 0.053. One learning rate in each regime behaved exactly as predicted, and the result, 0.553 mg/ml, equals the closed form.

### Gradient descent on the body model (~0:50)

> **Slide 11. Body model: no formula, and traps.** The figure `exp_loss_shape_and_gd.png` (wall and plateau) and the figure `exp_starting_values.png`. Highlight: "a₀ = 0.05 → one step to a ≈ −208 → reported 'converged'".

For the body there is no formula: L′ = 0 mixes exponentials at thirteen different times, so gradient descent is the only way.

*[Point to the loss shape.]*

The loss is not a parabola: a steep wall for positive a, a flat plateau for very negative a. Thao's rule holds only near the minimum, η < 2/L″ ≈ 0.027, and the start matters even more. From a₀ = 0.05 one step jumps to about −208, where the slope is almost zero, and the code reports "converged" at a meaningless value: a **false convergence**. So a small derivative does not prove a minimum, and we always check the final loss. A start from domain knowledge, a half-life of about 5 hours, so a₀ = −0.13, converges in 4 steps.

### 2.4 Interpreting the results (~0:45)

> **Slide 12. What the computer learned.** Two boxes: a = 0.553 mg/ml (55 mg per 100 ml) and a = −0.1434 h⁻¹ (13% leaves per hour), with the figure `exp_fit.png`. Bottom: T = ln 2 / |a| = 4.83 h (published 4.8 ± 1.1 h).
>
> **Slide 13. The latest coffee.** The figure `exp_bedtime.png` and the table of latest times for a 23:00 bedtime.

The cup model learned 0.553 mg/ml, about 55 mg per 100 ml. The body model learned a = −0.1434 per hour, so about 13% of the caffeine leaves each hour. Setting A·e^(aT) = A/2 gives the **half-life** T = ln 2 / |a| = **4.83 hours**. The published value for this study is 4.8 ± 1.1 hours.

*[Slide 13]*

Caffeine falls below a threshold N once t > ln(N/D)/a. No source gives a sleep threshold in mg, so we **assumed** N ≈ 34 mg, based on sleep advice from Gardiner et al. 2023. A Tall holds about 196 mg, needs about 13 hours, and so should be finished before 10:00 for a 23:00 bedtime. This answer is very sensitive: with other realistic half-lives and thresholds it ranges from about 7 to 24 hours.

### 2.5 Comparing the two models (~0:30)

> **Slide 14. Linear versus exponential.** The comparison table (report Table 4): shape of the loss, solve L′ = 0?, learning-rate threshold, effect of the start, main trap, role of gradient descent.

To compare: the cup loss is an exact parabola, solvable directly, and gradient descent only confirms a known answer; the trap is the units. The body loss has a wall and a plateau and no formula, so gradient descent is the only way we found the answer; the traps are the start and the stopping rule.

> **Slide 15. Try it yourself.** QR code to https://hangle02.github.io/MATH101-TEAM8/demo/ and a screenshot of the demo.

You can try both models yourself in our demo, choose your own start and learning rate, and plan your own last coffee.

---

## 3. Discussion (Hang, ~0:40)

> **Slide 16. Discussion.** Three columns: Strengths / Limitations / Extensions, two or three short bullets each.
>
> **Slide 17. Thank you. Questions?**

Our main **strength** is that every learning-rate regime was predicted by calculus before we ran the code, then observed on real data, and our half-life matches the published one.

The main **limitations** are these. The data are four cups from one chain and an average of 16 men. Real half-lives range from about 3 to 10 hours, and the threshold N is our assumption. So this is a mathematics exercise, not medical advice.

As an **extension**, learning A and a together would turn the derivative into a gradient with two partial derivatives, which is how real machine learning works.

*[Slide 17]*

Thank you. We are happy to take questions.

---

## Q&A (3 minutes)

**Thao** takes questions on the theory: loss, derivatives, learning rate, convergence, local minima. **Hang** takes questions on the application: data, model choices, A, N, results, limitations. If one is unsure, the other can add to the answer. The detailed answers on choosing η and the models are in `slides/qa_application.md`.

**Why does the line go through the origin? (Hang)**
An empty cup has no caffeine, and for one recipe the caffeine scales with volume. Espresso drinks are excluded because their caffeine comes in whole shots.

**Why is A fixed, and why 4.13? (Hang)**
The project requires one adjustable parameter. We put t = 0 at the measured peak, so A is the peak value 4.13 mg/L. Changing A by ±5% moves the half-life by about 0.45 h, inside the published spread.

**Why these learning rates, 0.01, 0.04, 0.06? (Hang or Thao)**
We first computed c = 18.86 from the data, which gives the boundaries 1/(2c) = 0.0265 and 1/c = 0.053. We then picked one value inside each regime, plus the two boundaries, to test each prediction.

**Why not take logarithms and fit a line? (Thao)**
That minimises the error in log(y), a different loss from the one the project asks for. We report it only for comparison: a ≈ −0.134 instead of −0.143.

**Where does η < 2/L″(a*) come from? (Thao)**
Near a minimum, Taylor's theorem makes any smooth loss look like a parabola with c = L″(a*)/2, so η < 1/c becomes η < 2/L″(a*). It only holds near the answer.

**How do you know which critical points are minima? (Thao)**
L′ is a cubic. Sign changes of L′ and the intermediate value theorem give three roots; L″ = 12a² − 4 is positive at the outer two (minima) and negative at the middle one (maximum).

**What does "false convergence" mean? (Hang)**
The code stops when |L′| is below a tolerance. On the plateau L′ is almost zero even though the loss is large, so it stops at the wrong place. Checking the loss, or starting from a sensible guess, avoids it.

**How did you choose N? (Hang)**
Gardiner et al. 2023 advise a 107 mg coffee at least 8.8 h before bed. With our decay rate that leaves about 34 mg, so we used that level. It is an assumption, and the answer depends on it.

**Does your application have two local minima? (Hang)**
No, both losses have one minimum, and the guideline says the application need not show it. Our body loss shows a different failure: false convergence on the plateau.

If you do not know an answer, say so and explain what you would check. The rubric gives credit for an honest, reasoned answer.
