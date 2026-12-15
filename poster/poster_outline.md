# Poster outline (80 × 120 cm, portrait)

Source of truth for every number: `report/main.tex` and the notebooks. The LaTeX poster is `poster/poster.tex`
(build: `cd poster && tectonic poster.tex`). Figures are `figures/poster_*.png`, made by `poster/make_poster_figures.py` (larger text, Times).

The poster tells one story in 7 numbered steps, following one reader with one cup:
a Tall brewed coffee at 15:00, bedtime at 23:00. Seven figures in total. Notation: `a_lin` (cup) and `a_exp` (body).

## Title band
- HOW LONG DOES YOUR COFFEE STAY IN YOUR BODY?
- A 15:00 coffee, a sleepless night, and a computer that learns why
- MATH101: Calculus | Project 2: Gradient descent | Team 8, with the five member names

## Left column (the question and how the computer learns)
1. **It is 15:00. One more coffee?** Everyday hook (office workers, drivers, parents, students); the question:
   a Tall at 15:00, sleep at 23:00, will the coffee be in the way?
2. **Two things we do not know**: caffeine per cup (linear `C = a·x`, Starbucks UK, 4 sizes) and how fast the body
   removes it (exponential `y = A e^{a_exp t}`, Healy et al. 1991 via PK-DB, `A = 4.13` mg/L).
3. **Let the computer learn a**: MSE loss, `a_{n+1} = a_n − η L′(a_n)`, converges iff `0 < η < 1/c` on `L = c(a − a_*)^2 + d`; cup loss has `c = (1/m)Σx²`.
   Figure `poster_learning_rate.png` (cup data, x in 100 ml: η = 0.01, 0.04, 0.06 converge / zigzag / diverge). Why not solve `L′ = 0`: possible for the cup, no formula for the body.
4. **What the computer learned**: `a = 0.553` mg/ml and `−0.1434` /h in words; half-life 4.83 h
   (published 4.8 ± 1.1 h). Figures: `poster_cup_fit.png`, `poster_body_fit.png`.
- **References** (five, short form).

## Right column (the answer, the warning, the take-home)
5. **Back to your 15:00 coffee**: `left(t) = D e^{a_exp (t − t_p)}`, `t_p = 0.75` h; Tall = 196 mg; at 23:00 about 69 mg is left, twice `N ≈ 34` mg.
   Figure: `poster_bedtime.png`. Table of the latest coffee for 23:00 (Short 12:47, Tall 09:59, Grande 07:58,
   Venti 06:24). Answer: the 15:00 Tall works until about 04:00.
6. **When the computer gets it wrong**: two side-by-side traps. (a) The wrong valley: tilted double well `(a²−1)² + a/2 + 1`, η = 0.05, stuck at a
   local minimum because `L′ = 0` there; fix: random restarts, 5 starts ≈ 98%. Figure `poster_two_minima.png`.
   (b) False convergence from `a₀ = 0.05` (a ≈ −208, a half-life of 12 s). Figure `poster_loss_wide.png`.
7. **What to take home**: derivatives let a computer learn; plan the last cup in the morning; check the start and final loss when
   the loss is not a parabola; limits (2.7–9.9 h, Blanchard & Sawers 1983). QR code to the demo
   (https://hangle02.github.io/MATH101-TEAM8/demo/).
- References moved to the bottom of the left column.

## Before printing
- Check that the demo URL behind the QR code opens (GitHub Pages enabled, repository public), and scan the printed QR.
- Print one region at 100 % on A4 to check that the smallest text is readable.
