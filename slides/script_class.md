# Presentation script: class presentation (slides)

**Audience:** instructor and classmates who know Calculus 1 but have not read our report.
**Slides:** `slides/coffee_slides_team8.pptx` (14 slides). The speaker notes in the deck hold a short version of this text.
**Based on:** `report/short.tex` (same structure: Introduction, 1 Mathematical model and analysis, 2 Application, 3 Discussion).
**Time:** 8–10 minutes of talk (about 1,440 spoken words, roughly 9.5 minutes at 150 words a minute plus pauses for pointing; rehearse with a timer, and if you run over, shorten slide 6 (solve L′ = 0) or the demo sentence on slide 14), then 3 minutes of Q&A.
**Speakers:** **Ta Thi Thao** opens and presents the mathematical model and theory; **Le Thu Hang** presents the application and discussion. The talk switches speaker only once: Thao → Hang.

Each part starts with the slide it belongs to and what is on it. Text in *[brackets]* is an action, not something to say.

| Slides | Part | Report section | Speaker | Time |
|---|---|---|---|---|
| 1 | Title | | Thao | 0:20 |
| 2–7 | How a computer learns: gradient descent | Introduction, 1.1–1.4 | Thao | 5:00 |
| 8–12 | Application: the coffee question, two models, results | 2.1–2.5 | Hang | 3:35 |
| 13–14 | Latest coffee, discussion, thank you | 2.4, 3 | Hang | 1:10 |
| | **Total** | | | **10:00** |

---

## Opening (Thao, ~0:20)

> **Slide 1. Title.** "How does a computer learn?"; Team 8 and names.

Good afternoon. We are Team 8, and our project is Project 2: how does a computer learn? I will start with the mathematics of gradient descent, and then Hang will show an application.

---

## 1. Mathematical model and analysis (Thao, ~5:00)

### What does it mean for a computer to learn? (~1:00)

> **Slide 2. How does a computer learn?** The guiding question as subtitle, three short statements (model, loss, hiker), and the picture of a hiker on a foggy hillside feeling the slope and stepping downhill.

Before any formulas: what does it mean for a computer to learn?

A model is a formula with an adjustable number a. The computer starts with a guess for a, compares its predictions with the data, and adjusts the guess to make them better. That adjusting is the learning.

To judge a guess we need a score, the **loss** L(a): large when the fit is poor, small when it is good. Learning means **finding the a where the loss is smallest**, the bottom of a valley.

*[Point to the picture.]*

But the computer cannot see the whole valley. Imagine standing on a hillside in fog. You cannot see the bottom, but you can feel which way the ground slopes under your feet. So you take a step downhill, feel the slope again, and repeat. That is **gradient descent**, and the slope is exactly what a derivative measures.

So our guiding question is: how can derivatives improve a prediction, and when might the process fail?

### 1.1 The geometric idea (~0:50)

> **Slide 3. The slope tells the computer which way to step.** The loss L(a) = (1/m) Σ (f_a(x_i) − y_i)², the update rule in a box, and the animation on L(a) = 2(a − 3)² + 1 with η = 0.1.

Now as formulas. For data points (x_i, y_i) and a model f_a, the loss is the average squared miss; squaring makes misses above and below both count.

*[Point to the graph.]*

L′(a) is the slope of the tangent line. If it is positive, the graph rises to the right, so downhill is to the left; if it is negative, downhill is to the right. So the computer repeats

**a_{n+1} = a_n − η·L′(a_n)**, with η > 0, the learning rate.

The step is long where the graph is steep and shrinks near the bottom. If L′ = 0, the guess stops moving.

### 1.2 Learning-rate analysis (~1:40)

> **Slide 4. Where the learning-rate limit comes from.** Seven numbered lines from L(a) = c(a − a*)² + d to 0 < η < 1/c.

How long may the steps be? Take a loss that is a parabola: c says how steep it is, and a* is the bottom.

*[Go down the lines.]*

Its derivative at the guess a_n is 2c(a_n − a*). Put that into the update rule and subtract a* from both sides. With the error e_n = a_n − a*, every step multiplies the error by the same factor:

**e_{n+1} = (1 − 2cη)·e_n**, so e_n = rⁿ·e_0 with r = 1 − 2cη.

The error goes to zero exactly when |r| < 1, which gives **0 < η < 1/c**.

> **Slide 5. It converges exactly when 0 < η < 1/c.** The five-row table of regimes and the animation with c = 2: η = 0.1, 0.4, 0.55.

*[Point to the table, row by row.]*

The value of r gives five behaviours: between 0 and 1 the guesses slide in from one side; at r = 0 one step lands on the answer; between −1 and 0 they zigzag in; at −1 they bounce forever; below −1 they diverge.

*[Point to the animation.]*

Here c = 2, so the limit is 0.5. With 0.1 the factor is 0.6 and the ball goes straight in. With 0.4 it is −0.6, so it zigzags but arrives. With 0.55 it is −1.2: each step starts downhill but overshoots the bottom and lands higher, so every jump is bigger than the last. Note that 0.1 and 0.4 both need 21 steps here: bigger steps are not always faster.

### 1.3 Gradient descent versus solving L′(a) = 0 (~0:40)

> **Slide 6. Why not just solve L′(a) = 0?** Left: the parabola, solved directly; L(a) = a² + e^a, where algebra gets stuck. Right: gradient descent reaching −0.3517 in 77 steps.

At a minimum L′ = 0. When algebra can solve that, we get the exact answer at once, with no learning rate and no start. For a parabola it can. But for L(a) = a² + e^a, the equation 2a + e^a = 0 has no solution in elementary functions, while gradient descent only evaluates the derivative and reaches −0.3517 in 77 steps. Near any minimum a smooth loss looks like a parabola with c = L″(a*)/2, so our rule still holds locally, as η < 2/L″(a*). The price is choosing η, a start and a stopping rule.

### 1.4 A limitation: two local minima (~0:40)

> **Slide 7. With two valleys, the start decides the answer.** L(a) = (a² − 1)² + ½a + 1, η = 0.05; starts −0.5 and 0.5; the fix 1 − 0.47⁵ ≈ 98%.

The derivative points downhill locally, not towards the deepest valley. We tilted a double well; the intermediate value theorem and the second-derivative test show two minima, at −1.057 and 0.930, and one maximum at 0.127.

*[Point to the two paths.]*

With η = 0.05, the start −0.5 reaches the best valley, but 0.5 ends in the worse one. It stays there because at any minimum L′ = 0, so a_{n+1} = a_n: it has no information about the other valley. One fix is **random restarts**. About 53% of starts succeed, so five starts succeed with probability 1 − 0.47⁵ ≈ 98%.

Now Hang will show an application with real data.

---

## 2. Application (Hang, ~3:35)

### The question (~0:20)

> **Slide 8. The question.** A clock: coffee at 15:00, bed at 23:00, and 04:00, when the caffeine finally falls low enough.

Thank you, Thao. Now our application. It is 15:00, you buy a medium coffee, and you want to sleep at 23:00. Will the caffeine still keep you awake? To answer, we need two numbers that nobody prints on the cup: how much caffeine is in it, and how fast the body removes it. Gradient descent can learn both from published data.

### 2.1–2.3 Two models and their results (~1:00)

> **Slide 9. Two models, each with one number to learn.** Left: C = ax on four Starbucks cups. Right: y = Ae^(at) on the Healy 1991 blood data. Both derivatives, both results, and the data sources.

The first model is **C = a·x**, with a the concentration in mg/ml. It goes through the origin because an empty cup has no caffeine, and for one recipe twice the volume gives twice the caffeine. Data: four sizes of Starbucks brewed coffee.

The second model is **y = A·e^(a·t)** for the blood level after the peak, because the body removes caffeine at a rate proportional to the amount present. Data: the average of 16 healthy men after 200 mg (Healy et al. 1991). We fit only from the peak and fix A at the measured peak, 4.13 mg/L.

We derived both derivatives by hand, checked them numerically, and wrote gradient descent ourselves. The cup model learned **55 mg per 100 ml**, the same value as solving L′ = 0 by hand. The body model learned its own a, a different number with different units: −0.1434 per hour, so about 13% leaves each hour. To keep them apart we call them a_lin and a_exp. A·e^(a_exp·T) = A/2 gives the **half-life T = ln 2/|a_exp| = 4.83 hours**. The published value is 4.8 ± 1.1 hours.

### Learning rates on the cup data (~0:45)

> **Slide 10. Theory predicted every learning rate on the cup data.** Path of a_n for three learning rates, the table of five η values, "How we chose η" and "Units matter".

The cup loss is exactly Thao's parabola, with c the mean of x², so we could predict every run in advance.

*[Point to the table.]* We did not pick these learning rates by trial. We computed c = 18.86 first, which gives the limits 0.0265 and 0.053, and then took one value in each regime: 0.01 below the first limit, the two limits themselves, 0.04 between them, and 0.06 just above. Each run behaved exactly as predicted: the measured ratio matched 1 − 2cη to four decimals.

One surprise was the units: in millilitres c is about 188,000, so even η = 0.01 explodes in three steps.

### The body model: a bad start (~0:50)

> **Slide 11. A bad start can stop at a wrong answer.** The body loss (wall and plateau), the table of four starts, "False convergence" and "How we catch it".

For the body there is no formula: L′ = 0 mixes exponentials at thirteen different times. The loss is not a parabola: a steep wall for positive a, a flat plateau for very negative a, and Thao's rule holds only near the minimum, η < 2/L″ ≈ 0.027.

*[Point to the row 0.05.]*

The start matters even more. From a₀ = 0.05 one step jumps to about −208, where the slope is almost zero, and the code reports "converged": a **false convergence**, meaning a half-life of 12 seconds. So a small slope does not prove a minimum; we check the final loss and the fitted curve. A start from a typical half-life of about 5 hours, a₀ = −0.13, converges in 4 steps.

### 2.5 Comparing the two models (~0:30)

> **Slide 12. Same method, two very different losses.** The comparison table (report Table 4).

To compare: the cup loss is an exact parabola, solvable directly, and gradient descent only confirms a known answer; the trap is the units. The body loss has a wall and a plateau and no formula, so gradient descent is the only way we found the answer; the traps are the start and the stopping rule. Neither loss has two valleys, so the trap of slide 7 does not arise here.

---

## Latest coffee and discussion (Hang, ~1:10)

> **Slide 13. A 15:00 Tall still leaves 69 mg at 23:00.** The caffeine curve after a Tall at 15:00, the table of latest times for a 23:00 bedtime, and Strengths / Limits / Next.

Back to the cup. A Tall has 354 ml, so about 196 mg. At 23:00, eight hours later, 69 mg is left, about twice our sleep limit of 34 mg. Here the two models work together: the cup model gives the dose D = a_lin·x, and the body model says the caffeine falls below a limit N once t > ln(N/D)/a_exp, which for a Tall is 13 hours. So for a 23:00 bedtime, the last Tall should be before 10:00, or a Short before 12:47.

*[Point to the three boxes.]*

Our main **strength** is that every learning-rate regime was predicted by calculus before we ran the code, and the half-life matches the published one. The **limits**: no source gives a sleep limit in mg; we derived 34 mg from Gardiner et al. 2023, and half-lives range from about 3 to 10 hours, so this is a maths exercise, not medical advice. **Next**, learning A and a together would turn the derivative into a gradient with two partial derivatives, which is how real machine learning works.

> **Slide 14. Thank you! Questions?** References, the QR code to the demo, and the repository link.

You can try both models in our demo with this QR code, and plan your own last coffee. To close: a derivative is enough to let a computer learn, as long as we choose the step and the start with care and check the result. Thank you. We are happy to take questions.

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
