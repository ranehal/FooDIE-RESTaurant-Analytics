# FoodieEats: launch film spec

**Goal.** Hungry people should laugh, then check the price.

**Idea.** Brutalist posters. No motion curves anywhere: cuts, steps and stamps on the beat.

## Output

1920 × 1080, 30 fps, 19.5 s (585 frames), H.264 with AAC sound, no voiceover. Built as HTML with a paused GSAP timeline and rendered frame by frame with HyperFrames.

## Time

Music at 104.45 BPM: one beat is 0.574 s, or 17.2 frames. Cuts and landings are placed against that beat.

## Look

- Acid yellow `#f0ff1c`, pink `#ff4fb0`, cyan `#22d3ff`, orange `#ff6a21`, red `#e01f2d`, black
- Archivo Black up to 560 px, Space Mono 700
- Borders 16 px, words run into pictures on purpose

## Motion

- Every cut falls on a beat (0.574 s) or half beat
- Pictures turn in 4 poses at 12 poses a second, no in-betweens
- Page scrolls in 42 px steps
- Titles stand still once they have landed; the end card holds

## Shots

| Time | Frames | What happens |
|---|---|---|
| 0 to 2.3 s | 0 to 68 | HUNGRY? / KHILGAON OR BANASREE |
| 2.3 to 4.6 s | 69 to 137 | 358 kitchens / 11,687 dishes |
| 4.6 to 6.9 s | 138 to 206 | Four plates. "Which is cheap?" |
| 6.9 to 10.9 s | 207 to 326 | Everything Chicken Pizza: ৳521 struck out, ৳311 |
| 10.9 to 13.8 s | 327 to 413 | 1,130 real lows, and what "low" means |
| 13.8 to 17.2 s | 414 to 515 | Real dashboard, "Brutal data." |
| 17.2 to 19.5 s | 516 to 584 | "Better bites." End card |

## Not allowed

No easing, no fades, no shadows, no rounded cards. No dark void with a glow, no purple gradient, no invented numbers or reviews.

## Facts

- Every price, date and total comes from this repo's own recorded data. The dashboard on screen is the live page.
- A price counts as a low only if it has been at least 3% and ৳1 higher before.

## Sound

Music: Mixkit, free licence. Effects: Pixabay licence. The sounds sit on visible actions.
