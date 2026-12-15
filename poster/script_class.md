# Presentation script: class poster session

**Audience:** instructor and classmates who know Calculus 1 but have not seen our project.
**Time:** 8–10 minutes of talk (about 1,150 words at a calm pace), then 3 minutes of Q&A.
**Poster:** `poster/MATH101-TEAM8-POSTER.pdf`, numbered blocks 1–7.

The speaker order below is a suggestion that follows each person's part of the work. Swap it freely, but keep the hand-off lines so the talk flows. Text in *[brackets]* is an action, not something to say.

| Part | Blocks | Speaker | Time |
|---|---|---|---|
| Opening and question | title, 1 | Nguyen Thi Hai An | 1:00 |
| Two models and the data | 2 | Nguyen Ngoc Anh Thu | 1:30 |
| The mathematics of gradient descent | 3 | Ta Thi Thao | 2:30 |
| What the computer learned, back to the coffee | 4, 5 | Le Thu Hang | 2:00 |
| When it goes wrong | 6 | Le Thu Hang | 1:15 |
| Take-home and demo | 7 | Nguyen Thi Hai An | 0:45 |

---

## 1. Opening (Hai An, ~1:00)

*[Stand beside the clock at the top right.]*

Good morning. We are Team 8, and our project is Project 2: how does a computer learn? The method is **gradient descent**, and we used it to answer an everyday question: how long does your coffee stay in your body?

*[Point to block 1.]*

Here is the situation. It is 15:00, you buy a Tall brewed coffee, and you want to sleep at 23:00. Will the coffee still keep you awake?

To answer, we need two numbers that nobody prints on the cup: how much caffeine is in the cup, and how fast the body removes it. We let a computer learn both numbers from real data, using only derivatives. Anh Thu will show you the two models.

## 2. Two models and the data (Anh Thu, ~1:30)

*[Point to the left box of block 2.]*

The first question is how much caffeine is in my cup. We model caffeine as proportional to volume: **C = a·x**, where x is the cup volume in millilitres and a is the concentration in milligrams per millilitre. The line goes through the origin for a physical reason: an empty cup has no caffeine, and for the same recipe, twice the coffee means twice the caffeine. Our data are the four sizes of Starbucks UK brewed coffee.

*[Point to the right box.]*

The second question is how fast the body removes caffeine. After the peak, the blood level drops by the same fraction every hour, so we use **y = A·e^(a·t)**. Here t is hours after the peak and a is the elimination rate, which is negative. The project allows only one adjustable parameter, so we fixed A. We set A = 4.13 mg/L, the measured peak, and we start the clock at the peak. The data are blood levels of 16 healthy men after 200 mg of caffeine, from Healy et al. 1991, digitised in the PK-DB database. We fit only the falling part. Before the peak the body is still absorbing caffeine, and an exponential decay cannot describe that.

*[Point to the chain under the boxes.]*

Each model has one unknown number a. Together they answer the question: the cup size gives the dose D, the dose decays in the body, and we compare what is left at bedtime with a sleep threshold N. Thao will explain how the computer finds a.

## 3. The mathematics (Thao, ~2:30)

*[Point to the loss formula in block 3.]*

For either model, a guess a is scored by the **loss**: the mean squared error between the model and the data, measured on the original y-values. A good a has a small loss, so learning means finding the a at the bottom of the graph of L.

*[Point to the black update box.]*

The derivative tells us the direction. If L′(a) is positive, the graph goes up to the right, so we should move left; if it is negative, we move right. So we always step against the derivative:

**a_{n+1} = a_n − η·L′(a_n)**,

where η, the learning rate, is the step size. We derived L′(a) by hand for both models and checked it against numerical differences.

A downhill direction does not mean every step goes downhill. The derivative only describes the graph near a_n. If the step is too long, we jump over the bottom and land higher on the other side.

We can make this exact. Suppose the loss is a parabola, L(a) = c(a − a*)² + d. Then L′(a) = 2c(a − a*). Subtract a* from both sides of the update and we get

**e_{n+1} = (1 − 2cη)·e_n**, where e_n = a_n − a* is the error.

Each step multiplies the error by the same number r = 1 − 2cη. The error goes to zero exactly when |r| < 1, which means **0 < η < 1/c**. The sign of r gives the shape. If r is between 0 and 1, the guesses slide in smoothly. If r is between −1 and 0, they zigzag around the answer but still converge. If r is below −1, they zigzag further out and diverge.

*[Point to the small figure.]*

The cup loss is exactly such a parabola, with c equal to the mean of x². With x in units of 100 ml, c = 18.86, so the limit is 1/c ≈ 0.053. The figure shows all three behaviours. η = 0.01 converges smoothly, 0.04 zigzags and converges, and 0.06 blows up. The measured ratios match 1 − 2cη to four decimals.

*[Point to "Why not just solve L′(a) = 0?"]*

Why not just solve L′(a) = 0? For the cup we can: a* = Σx_i y_i / Σx_i², and gradient descent gives the same value. For the body, L′(a) = 0 mixes terms like e^(a·t) for thirteen different times, and it has no formula. Stepping downhill is the only way we found the answer. Thu Hang will show what the computer learned.

## 4. What the computer learned, and back to the coffee (Thu Hang, ~2:00)

*[Point to the table in block 4.]*

For the cup, the computer learned a = 0.553 mg/ml, which is 55 mg of caffeine per 100 ml. For the body it learned a = −0.1434 per hour, so about 13% of the caffeine leaves each hour, because 1 − e^(−0.1434) ≈ 0.13.

From the exponential model we get the **half-life**. Setting A·e^(aT) = A/2 gives T = ln 2 / |a| = **4.83 hours**. That is very close to the published value of 4.8 ± 1.1 hours, and it is a useful check that the method worked.

*[Point to the two fitted plots.]*

On the left, the line passes close to all four cups. On the right, the curve follows the blood data, though not perfectly: the real data fall a bit faster at first and slower later.

*[Move to block 5.]*

Now back to the 15:00 coffee. A Tall is 354 ml, so it holds D = 0.553 × 354 ≈ 196 mg. The caffeine peaks about 0.75 hours after drinking, then decays with our learned rate. Caffeine drops below a threshold N when

**t = t_p + ln(D/N) / |a|**.

For N we assumed about 34 mg. This is our assumption, based on a 2023 meta-analysis of caffeine and sleep by Gardiner et al.

At 23:00 the Tall still leaves about **69 mg, twice the threshold**. It only falls below 34 mg at about **04:00**. The table gives the latest time for each cup size if you want to sleep at 23:00. A Tall should be finished before 10:00, and a Short before 12:47.

## 5. When the computer gets it wrong (Thu Hang, ~1:15)

*[Point to "The wrong valley" in block 6.]*

Gradient descent has limits. With two valleys, the starting point decides which one we reach. At any bottom L′(a) = 0, so a_{n+1} = a_n and the computer stops, even if it is in the worse valley. It has no information about the deeper valley elsewhere. One fix is **random restarts**: run from several random starts and keep the best. If each start succeeds with probability one half, five starts all fail only with probability (1/2)^5, so we succeed about 97% of the time.

*[Point to "Stopping on a flat part".]*

Our own body loss shows a second problem. It is not a U shape: there is a steep wall for a > 0 and an almost flat plateau for very negative a. Starting from a = 0.05, the first step lands at a ≈ −208. The slope there is almost zero, so the computer thinks it has finished. That is a **false convergence**. A small derivative does not prove you are at a minimum, so we always check the final loss as well.

## 6. Take-home and demo (Hai An, ~0:45)

*[Point to block 7.]*

Three take-home messages. First, a derivative is enough to let a computer learn from data: every step goes downhill on the loss. Second, coffee stays far longer than it feels, so plan your last cup in the morning. Third, when the loss is not a parabola, check the start and the final loss.

Our results also have limits. The data are an average of 16 men, real half-lives range from about 2.7 to 9.9 hours between people, and the threshold N is our assumption. So this is not medical advice.

*[Point to the QR code.]*

You can scan this code to run gradient descent yourself, break it with a big learning rate, and plan your own last coffee. Thank you, and we are happy to take questions.

---

## Q&A preparation (3 minutes)

Keep answers short and honest. Anyone can answer, but these people know each topic best.

**Why does the line go through the origin? (Anh Thu)**
An empty cup has no caffeine, and for one recipe the caffeine scales with volume. We excluded espresso drinks because their caffeine comes in whole shots, not in proportion to volume.

**Why is A fixed, and why 4.13? (Anh Thu)**
The project requires one adjustable parameter. A is the level at t = 0, and we put t = 0 at the measured peak, so A is the peak value 4.13 mg/L. Changing A by ±5% moves the half-life by about 0.45 h, which is well inside the published spread.

**Why not take logarithms and fit a straight line? (Thao)**
That minimises the error in log(y), which is a different loss from the one the project asks for, so we report it only as a comparison. It gives a ≈ −0.134 per hour instead of −0.143.

**Where does η < 1/c come from, and what about the exponential model? (Thao)**
From e_{n+1} = (1 − 2cη)e_n we need |1 − 2cη| < 1. The exponential loss is not a parabola, but near the minimum it looks like one with c = L″(a*)/2. That gives the local limit η < 2/L″(a*) ≈ 0.027, and it only holds near the answer.

**Why does the learning rate depend on the units of x? (Thao)**
c is the mean of x². With x in ml, c ≈ 188,624, so the limit is tiny; with x in 100 ml, c = 18.86. Rescaling the input changes the curvature, which is why machine learning normalises its inputs.

**What does "false convergence" mean exactly? (Thu Hang)**
The stopping rule is |L′(a_n)| below a tolerance. On the flat plateau L′ is almost zero even though the loss is large, so the rule stops at the wrong place. Checking the loss value, or starting from a sensible guess such as a = −0.13 (a half-life of about 5 h), avoids it.

**How did you choose N = 34 mg? (Thu Hang)**
Gardiner et al. 2023 advise stopping about 107 mg of caffeine at least 8.8 h before bed. With our decay rate, that leaves about 34 mg at bedtime, so we used that as a "safe" level. It is an assumption, and the answer depends on it: with N = 20 mg a Tall needs about 16.6 h instead of 13 h.

**Is this true for everyone? (anyone)**
No. The data are an average of 16 healthy men. Smoking, pregnancy, some medicines and genetics change the half-life a lot. Our model shows the method; it is not personal medical advice.

**Can the method get stuck in your application? (Thu Hang)**
The cup loss is a parabola, so it has only one minimum. The body loss also has one minimum, but its plateau causes false convergence. That is why we studied the two-valley problem on a separate test function.

**What would you do next? (Hai An)**
Learn A and a together, so the derivative becomes a gradient with two partial derivatives, as in real machine learning. We could also fit individual people instead of the average, and model the absorption phase as well.

If you do not know an answer, say so and explain what you would check. The rubric gives credit for an honest, reasoned "we did not test that".
