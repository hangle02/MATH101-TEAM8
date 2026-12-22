# Presentation script: class presentation (slides)

**Audience:** instructor and classmates who know Calculus 1 but have not read our report.
**Slides:** `slides/coffee_slides_team8.pptx` (14 slides). The speaker notes in the deck hold a short version of this text.
**Based on:** `report/short.tex` (same structure: Introduction, 1 Mathematical model and analysis, 2 Application, 3 Discussion).
**Time:** 8–10 minutes of talk (about 1,500 spoken words, roughly 9.5–10 minutes at 150 words a minute plus pauses for pointing; rehearse with a timer, and if you run over, shorten slide 6 (solve L′ = 0) or the demo sentence on slide 14), then 3 minutes of Q&A.
**Speakers:** **Ta Thi Thao** opens and presents the mathematical model and theory; **Le Thu Hang** presents the application and discussion. The talk switches speaker only once: Thao → Hang.

Each part starts with the slide it belongs to and what is on it. Text in *[brackets]* is an action, not something to say.

| Slides | Part                                                  | Report section         | Speaker | Time            |
| ------ | ----------------------------------------------------- | ---------------------- | ------- | --------------- |
| 1      | Title                                                 |                        | Thao    | 0:20            |
| 2–7   | How a computer learns: gradient descent               | Introduction, 1.1–1.4 | Thao    | 5:00            |
| 8–12  | Application: the coffee question, two models, results | 2.1–2.5               | Hang    | 3:35            |
| 13–14 | Latest coffee, discussion, thank you                  | 2.4, 3                 | Hang    | 1:10            |
|        | **Total**                                       |                        |         | **10:00** |

---

## Opening (Thao, ~0:20)

> **Slide 1. Title.** "How does a computer learn?"; Team 8 and names.

Good afternoon, everyone. We're Team 8, and our project asks a simple question: how does a computer learn? I'll start with the math behind gradient descent, and then Hang will show how it works on a real-world problem—coffee.

---

## 1. Mathematical model and analysis (Thao, ~5:00)

### What does it mean for a computer to learn? (~1:00)

> **Slide 2. How does a computer learn?** The guiding question as subtitle, three short statements (model, loss, hiker), and the picture of a hiker on a foggy hillside feeling the slope and stepping downhill.

Before jumping into formulas, let's ask: what does it actually mean for a computer to learn?

Think of a model as a formula with one adjustable number, a. The computer starts with a guess for a, compares its predictions against real data, and tweaks that guess to do better. That tweaking is the learning.

To judge how good a guess is, we use a score called the **loss**, L(a)—high when the fit is poor, low when it's good. So learning just means **finding the a that makes the loss smallest**—the bottom of a valley.

*[Point to the picture.]*

The catch is, the computer can't see the whole valley. Imagine standing on a foggy hillside. You can't see the bottom, right? You can only feel which way the ground slopes under your feet, step downhill, feel the slope again, and repeat. That's **gradient descent**—and that slope is literally the derivative.

So our guiding question is: how can derivatives improve a prediction, and when might the process fail?

### 1.1 The geometric idea (~0:50)

> **Slide 3. The slope tells the computer which way to step.** The loss L(a) = (1/m) Σ (f_a(x_i) − y_i)², the update rule in a box, and the animation on L(a) = 2(a − 3)² + 1 with η = 0.1.

Now let's put that into math. Given data points and a model f_a, our loss is the average squared error—we square each miss so errors above and below don't cancel out.

*[Point to the graph.]*

Here, the derivative L′(a) is the slope of the tangent line. If L′ is positive, the curve rises to the right, so downhill is to the left; if it's negative, downhill is to the right. Either way, we step opposite the derivative:

**a_{n+1} = a_n − η · L′(a_n)**, where η > 0 is the **learning rate**.

Where the hill is steep, steps are big; near the bottom, the slope flattens out, so the steps shrink automatically. Once L′ hits zero, we stop.

### 1.2 Learning-rate analysis (~1:40)

> **Slide 4. Where the learning-rate limit comes from.** Seven numbered lines from L(a) = c(a − a*)² + d to 0 < η < 1/c.

That raises an obvious question: how big can the step size η be before we overshoot? Let's test this on a parabola, where c controls how steep it is and a* is the bottom.

*[Go down the lines.]*

At our guess a_n, the derivative is 2c(a_n − a*). Plugging that into the update rule and subtracting a* from both sides gives a neat pattern for the error, e_n = a_n − a*. Every step multiplies the error by the same factor:

**e_{n+1} = (1 − 2cη) · e_n**, so **e_n = rⁿ · e_0**, with r = 1 − 2cη.

That error shrinks to zero precisely when |r| < 1—which gives us our speed limit: **0 < η < 1/c**.

> **Slide 5. It converges exactly when 0 < η < 1/c.** The five-row table of regimes and the animation with c = 2: η = 0.1, 0.4, 0.55.

*[Point to the table, row by row.]*

Depending on r, we see five behaviors here. Between 0 and 1, guesses slide smoothly in from one side. At r = 0, one step lands right on the answer. Between −1 and 0, they zigzag in; at −1, they bounce forever; and below −1, they blow up.

*[Point to the animation.]*

In the animation, c = 2, so the limit 1/c is 0.5. With η = 0.1, the ball glides straight down. With 0.4, it zigzags across the valley, though it still arrives—in fact, 0.1 and 0.4 both take 21 steps, so bigger steps aren't always faster! And at 0.55, past our 0.5 limit, each step overshoots higher up the other wall and diverges.

### 1.3 Gradient descent versus solving L′(a) = 0 (~0:40)

> **Slide 6. Why not just solve L′(a) = 0?** Left: the parabola, solved directly; L(a) = a² + e^a, where algebra gets stuck. Right: gradient descent reaching −0.3517 in 77 steps.

You might be wondering: in Calculus 1, we just set L′(a) = 0—so why not solve that directly? When algebra works, like on a parabola, you totally should: one calculation gives the exact answer, with no learning rate or starting guess. Try L(a) = a² + e^a, though, and 2a + e^a = 0 has no closed-form solution. Gradient descent doesn't mind—it just evaluates the derivative step by step and reaches −0.3517 in 77 steps. Plus, since any smooth loss looks like a parabola near its bottom with c = L″(a*)/2, our rule still holds locally as **η < 2 / L″(a*)**. The trade-off is choosing η, a start, and when to stop.

### 1.4 A limitation: two local minima (~0:40)

> **Slide 7. With two valleys, the start decides the answer.** L(a) = (a² − 1)² + ½a + 1, η = 0.05; starts −0.5 and 0.5; the fix 1 − 0.47⁵ ≈ 98%.

There's one more catch: the derivative only sees the slope right under its feet, not where the deepest valley is. Here we tilted a two-valley curve; the Intermediate Value Theorem and the second-derivative test confirm two local minima—at −1.057 and 0.930—with a peak at 0.127.

*[Point to the two paths.]*

Starting at −0.5 takes us to the true minimum, while starting at +0.5 traps us in the shallower one—because once L′ = 0, the steps stop, blind to the deeper valley next door. A simple fix is **random restarts**: about 53% of random starts succeed here, so trying five starts boosts our success rate to 1 − 0.47⁵, or **98%**.

Now I'll pass it over to Hang to show how this works on real data.

---

## 2. Application (Hang, ~3:35)

### The question (~0:20)

> **Slide 8. The question.** A clock: coffee at 15:00, bed at 23:00, and 04:00, when the caffeine finally falls low enough.

Thank you, Thao. Now let's see this in action. Have you ever wondered how long an afternoon coffee stays in your system? Say it's 3 PM—15:00 on the clock—you grab a medium coffee, and you want to sleep at 11 PM (23:00). Will that caffeine still keep you awake? To find out, we need two numbers nobody prints on the cup: how much caffeine is inside, and how fast your body clears it out. Gradient descent can learn both from published data.

### 2.1–2.3 Two models and their results (~1:00)

> **Slide 9. Two models, each with one number to learn.** Left: C = a_lin·x on four Starbucks cups. Right: y = A·e^(a_exp·t) on the Healy 1991 blood data. Both derivatives, both learned values with units, and the data sources.

So we built two separate models, each with its own parameter to learn—so to keep them apart, we call them **a_lin** and **a_exp**, since they have completely different units.

On the left is the cup model, **C = a_lin · x**, where **a_lin** is the caffeine concentration, measured in **mg per 100 ml**. The line passes through the origin because an empty cup has zero caffeine, and for one brew recipe, twice the volume means twice the caffeine. We fit this on four sizes of Starbucks brewed coffee.

On the right is the body model, **y = A · e^(a_exp · t)**, tracking blood caffeine after the peak, where **a_exp** is the decay rate, measured in **per hour (h⁻¹)**, since the body clears caffeine proportional to how much is left. Using Healy and colleagues' data—an average of 16 healthy men after 200 mg—we fit from the peak onward and fixed A at 4.13 mg/L.

We derived both derivatives by hand, checked them numerically, and coded gradient descent ourselves. The cup model learned **a_lin = 55 mg per 100 ml** (or **0.55 mg/ml**), matching L′ = 0 by hand. Meanwhile, the body model learned **a_exp = −0.1434 per hour (h⁻¹)**—meaning about 13% clears out each hour. From a_exp, we get a **half-life of 4.83 hours**, matching the published 4.8 ± 1.1 hours.

### Learning rates on the cup data (~0:45)

> **Slide 10. Theory predicted every learning rate on the cup data.** Path of a_n for three learning rates, the table of five η values, "How we chose η" and "Units matter".

Looking closer at the cup model: its loss is an exact parabola, with c equal to the mean of x², so we could predict every run ahead of time.

*[Point to the table.]* We didn't pick these learning rates by guesswork. From the data we found c = 18.86, giving the thresholds 0.0265 and 0.053. We then tested both boundaries plus one value inside each regime: 0.01, 0.04, and 0.06. Every run matched our theoretical error ratio 1 − 2cη to four decimal places.

One fun surprise was how much units matter: if we use raw milliliters instead of 100 ml units, c shoots up to 188,000—making the curve so steep that even η = 0.01 blows up in just three steps!

### The body model: a bad start (~0:50)

> **Slide 11. A bad start can stop at a wrong answer.** The body loss (wall and plateau), the table of four starts, "False convergence" and "How we catch it".

The body model is much trickier. Setting L′ = 0 mixes exponentials at thirteen different times, so there's no exact formula. And instead of a parabola, the loss has a steep wall for positive a and a flat plateau on the left—so Thao's rule only holds near the minimum, η < 0.027.

*[Point to the row 0.05.]*

Here, your starting point is critical. Starting slightly positive at a₀ = 0.05, that steep wall flings us to −208 in a single step! Out on the plateau, the slope is nearly zero, so the code stops and claims success. That's **false convergence**—predicting a 12-second half-life. It shows a tiny slope doesn't guarantee a minimum; we always check the final loss and fitted curve. Starting from a realistic 5-hour half-life, a₀ = −0.13, converges in 4 steps.

### 2.5 Comparing the two models (~0:30)

> **Slide 12. Same method, two very different losses.** The comparison table (report Table 4).

Comparing the two side by side: the cup loss is a clean parabola we can solve directly, so gradient descent just confirms the answer—and the trap is units. The body loss has a wall, a plateau, and no formula, so we truly need gradient descent—and the traps are the starting point and stopping rule. Neither has two valleys, so local-minima trap doesn't appear here.

---

## Latest coffee and discussion (Hang, ~1:10)

> **Slide 13. A 15:00 Tall still leaves 69 mg at 23:00.** The caffeine curve after a Tall at 15:00, the table of latest times for a 23:00 bedtime, and Strengths / Limits / Next.

Now, back to our coffee! A 354 ml Tall has about 196 mg of caffeine. Eight hours later at 11 PM (23:00), **69 mg** is still left—about twice our 34 mg sleep limit. Combining both models—using the cup model for the initial dose D, and solving the body model for when caffeine drops below that limit—a Tall takes **13 hours** to clear. So for an 11 PM bedtime, finish a Tall before **10 AM**, or a Short before **12:47 PM**.

*[Point to the three boxes.]*

To reflect: our main **strength** is that calculus predicted every learning-rate regime in advance, and our half-life matches published data. For **limitations**, there's no universal mg sleep limit—we estimated 34 mg from a 2023 study by Gardiner and colleagues—and personal half-lives vary from 3 to 10 hours, so this is a math exercise, not medical advice! **Next**, learning A and a together would turn our derivative into a two-variable gradient—how real machine learning works.

> **Slide 14. Thank you! Questions?** References, the QR code to the demo, and the repository link.

Feel free to scan this QR code to try our interactive demo and plan your own coffee cutoff. To wrap up: a Calculus 1 derivative is enough to let a computer learn—provided we pick the step size and start carefully, and sanity-check the result. Thank you! We'd love to take your questions.

---

## Q&A (3 minutes)

**Thao** takes questions on the theory: loss, derivatives, learning rate, convergence, local minima. **Hang** takes questions on the application: data, model choices, A, N, results, limitations. If one is unsure, the other can add to the answer. The detailed answers on choosing η and the models are in `slides/qa_application.md`.

**Why does the line go through the origin? (Hang)**
Because an empty cup naturally has zero caffeine, and for brewed coffee made with one recipe, caffeine scales directly with volume. That's also why we left out espresso drinks—their caffeine jumps in whole shots rather than smoothly with cup size.

**Why is A fixed, and why 4.13? (Hang)**
First, the project asks for a model with a single adjustable parameter. Second, since we set t = 0 right at the measured peak, A is simply that peak concentration of 4.13 mg/L. We also checked sensitivity: shifting A by ±5% moves the half-life by only about 0.45 hours, well within the published range.

**Why these learning rates, 0.01, 0.04, 0.06? (Hang or Thao)**
We didn't guess them. First we computed c = 18.86 from the data, which gave us the exact regime boundaries 1/(2c) = 0.0265 and 1/c = 0.053. Then we picked one clean number inside each regime, plus the two boundaries themselves, to test every theoretical prediction.

**Why not take logarithms and fit a line? (Thao)**
Taking logs minimizes the squared error in log(y), which is a different loss function from the actual blood-level loss our project asks us to minimize. We did run it for comparison, though—it gives a ≈ −0.134 instead of −0.143.

**Where does η < 2/L″(a*) come from? (Thao)**
By Taylor's theorem, near a minimum any smooth loss curve looks locally like a parabola with steepness c = L″(a*)/2. Plugging that into our parabola rule η < 1/c gives η < 2/L″(a*)—keeping in mind it only holds close to the minimum.

**How do you know which critical points are minima? (Thao)**
Here L′ is a cubic. Sign changes of L′ together with the Intermediate Value Theorem guarantee three roots. Then we check the second derivative, L″ = 12a² − 4: it's positive at the outer two roots, confirming local minima, and negative at the middle root, confirming a local maximum.

**What does "false convergence" mean? (Hang)**
Our code stops whenever |L′| drops below a small tolerance. Out on that flat plateau, the slope is almost zero even though the loss is huge, so the algorithm thinks it's done and stops at a terrible answer. Checking the final loss—or starting from a physically reasonable guess—prevents that.

**How did you choose N? (Hang)**
Gardiner and colleagues (2023) recommend finishing a 107 mg coffee at least 8.8 hours before bed. Plugging 8.8 hours into our decay curve leaves about 34 mg in the body, so we used 34 mg as our threshold. It's definitely a modeling assumption, and the cutoff times shift if you change N.

**Does your application have two local minima? (Hang)**
No—both of our real-world losses have just one minimum, and the project guideline notes that the application doesn't have to exhibit multiple minima. Instead, our body model highlights a different real-world failure mode: false convergence on a flat plateau.

If you do not know an answer, say so and explain what you would check. The rubric gives credit for an honest, reasoned answer.
