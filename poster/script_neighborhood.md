# Presentation script: "Welcome to the Neighborhood" showcase

**Audience:** visitors walking past the poster: students from other courses, staff, families. Assume no calculus. Visitors stay one to three minutes, often in small groups, and some arrive halfway through.
**Goal:** tell the coffee story, show the answer, and get people to try the demo. Keep the mathematics to one idea: *the computer improves its guess by walking downhill.*
**Poster:** `poster/MATH101-TEAM8-POSTER.pdf`.

Text in *[brackets]* is an action, not something to say. Use the 30-second version when it is busy and the 2–3 minute version when someone stays.

---

## Opening hook (pick one)

- "Do you drink coffee in the afternoon? *[wait]* Want to know when it really leaves your body?"
- "Guess when you can sleep if you drink coffee at 3 pm coffee is still in you at 11 pm."
  *[Let them guess, then point to the 69 mg in the clock.]*
- "We taught a computer to answer a coffee question using one idea from calculus. Can I show you in two minutes?"

---

## 30-second version

*[Point to the clock at the top right.]*

Say you drink a Tall coffee at 3 pm and want to sleep at 11. At bedtime there are still about 69 milligrams of caffeine in your body, twice what we take as a safe level for sleep. It does not drop below that level until about 4 am.

*[Point to the table in block 5.]*

If you want to sleep at 11, finish a Tall before 10 in the morning.

We got these numbers by letting a computer learn from real data, and you can try it yourself with this QR code.

---

## 2–3 minute version

### 1. The question (~20 s)

*[Point to block 1.]*

It is 3 pm, you order a Tall coffee, and you want to sleep at 11 pm. Will the coffee still be in the way? To answer that, we need two things nobody prints on the cup.

### 2. Two things we do not know (~30 s)

*[Point to the two boxes in block 2.]*

First, how much caffeine is in my cup? Bigger cup, more caffeine, so we need the caffeine per 100 ml. Second, how fast does my body get rid of it? After the peak, the body removes the same share every hour, so we need that share.

For the cup we used the official caffeine values for four Starbucks sizes. For the body we used a published medical study that measured caffeine in the blood of 16 people for two days after one dose.

### 3. How a computer learns (~40 s)

*[Point to the black box in block 3, or draw a U shape in the air.]*

This is the calculus part, and it is just one idea. The computer starts with a guess. It measures how wrong the guess is compared with the data; call that the error. Picture the error as a valley. The derivative tells the computer which way is downhill, so it takes a step down, measures again, and repeats until it reaches the bottom.

*[Point to the small zigzag figure.]*

The size of each step matters. Small steps get there slowly. Steps that are too large overshoot, and the guesses bounce further and further away, like the orange line here. Choosing the step size is part of the skill.

This method is called **gradient descent**. It is the same basic idea that trains much larger AI models.

### 4. What it learned (~20 s)

*[Point to block 4.]*

The computer learned two numbers. A cup has about 55 mg of caffeine per 100 ml, and about 13% of the caffeine leaves your body each hour. That means half of it is gone after about 4.8 hours, which matches what the doctors measured.

### 5. The answer (~30 s)

*[Point to the curves and table in block 5.]*

Each curve is one cup size, and the dashed line is the level we chose as "safe for sleep". A Tall at 3 pm is still at about 69 mg at 11 pm, twice that level. It only drops below it around 4 am. So if you want to sleep at 11, finish a Tall before about 10 am, or a Short before about 1 pm.

### 6. When it goes wrong (optional, ~15 s, for curious visitors)

*[Point to block 6.]*

The computer can also be fooled. If the landscape has two valleys, it can get stuck in the wrong one, a bit like a hiker in fog. A simple fix is to start from several random places and keep the best result.

### 7. Close (~15 s)

*[Point to the QR code.]*

Scan this to try it yourself: you can push the computer down the valley, make it overshoot with a big step, and work out when your own last coffee should be. One caution: this is an average of 16 people, and some people clear caffeine twice as fast or twice as slow, so it is a rough guide, not medical advice.

---

## Short answers to likely visitor questions

**Does this apply to me?**
Roughly. The data are an average. Smoking speeds up caffeine removal; pregnancy and some medicines slow it down a lot. Half-lives range from about 3 to 10 hours between people.

**What about tea, energy drinks or espresso?**
The body part works the same way for any caffeine. Only the amount in the drink changes. Espresso is counted in shots, not by volume, so we left it out of the cup model.

**What is the "safe" level?**
It is our assumption, about 34 mg, based on a 2023 review of caffeine and sleep studies. A stricter level makes the latest coffee even earlier.

**Why use a computer if you can do the maths by hand?**
For the cup we can, and the computer gets the same answer. For the body there is no formula for the best number, so stepping downhill is the practical way. That is exactly why computers learn this way.

**What does this have to do with AI?**
Models like chatbots learn in the same way. They step downhill on an error, just with billions of numbers instead of one.

---

## Tips for the stand

- Let the visitor guess first. People remember the answer to a question they tried to answer themselves.
- Point while you talk, and keep moving in the order of the blocks: top left, then down, then right.
- Say numbers in words and round them: "about 70 milligrams", "around 4 in the morning".
- Have the demo open on a phone or laptop for visitors who do not want to scan.
- If a math student stops by, switch to the class script for block 3.
