# Task_05_Descriptive_Stats

This project evaluates how accurately a large language model can answer factual and
judgment-oriented questions about the 2026 Syracuse University Women's Lacrosse player
statistics.

Python was used to calculate verified ground-truth results. The same questions were then
put to two different LLMs, ChatGPT and Gemini, and their answers were checked against
the Python results.

## Dataset

The project uses publicly available 2026 Syracuse University women's lacrosse statistics.

Source: https://cuse.com/sports/womens-lacrosse/stats/2026

The original dataset is not included in this repository. Download the data from the
source page and save it locally as: `su_wlax_2026_player_stats_exact_headers.csv`

## Phase A: Ground Truth and Baseline LLM Evaluation

In Phase A, I tested whether ChatGPT 5.1 and Gemini 3.6 Flash could answer factual
questions directly from the uploaded CSV. I asked both models to identify a player's
games played and started, the team's total points, the highest points-per-game among
regular contributors, the team's total card count, and the best shooting percentage
among players with a meaningful number of shots.

The Python ground truth showed the team totaled 287 points and 87 combined cards (0 red,
20 yellow, 67 green) across the season. Molly Guzik led the team in points-per-game at
2.70, and Emma Muchnick had the best shooting percentage among qualified shooters at
44.6%.

Both models answered four of the five questions correctly, including the games-played
lookup, the team point total, the points-per-game leader, and the card total, all of
which matched the Python output exactly. The fifth question exposed a real weakness in
ChatGPT: asked for the best shooting percentage among players with at least 20 shots,
it answered Mackenzie Rich at 88.1%. That number is real, but it belongs to a different
column, Rich's shots-on-goal rate (`sog%`), not her shooting percentage (`sh%`, actually
40.5%). The model picked the more impressive-looking of two similarly named percentage
columns and reported it with the same confidence as its correct answers, with no hedge
or indication anything was off. Gemini answered the same question correctly. This was
a useful finding: the failure wasn't about dataset size or reasoning depth, it was about
disambiguating two near-identical column names sitting next to each other in the table.

## Phase B: Derived Metrics and Judgment Questions

Phase B moved beyond direct lookups and required measurable definitions for two
qualitative concepts: who is the team's biggest overall contributor, and whether the
team is relatively stronger on offense or defense. Rather than letting the models invent
their own criteria, I defined both metrics explicitly in `metrics_defination.md` before
asking any judgment question.

The Game Changer Score combines each eligible player's (minimum 10 games played)
per-game rates for goals, assists, ground balls, caused turnovers, and draw controls,
each min-max normalized and weighted 30/20/20/15/15. The Offense/Defense Balance score
compares the team's average normalized points-per-game against its average normalized
defensive-activity rate (ground balls plus caused turnovers plus draw controls per
game), to identify which unit is comparatively weaker.

My independent Python calculation identified Molly Guzik as the top Game Changer at
0.577, well ahead of Caroline Trinkaus (0.372) and Izzy Lahah (0.361), and found the
team's offense (0.303) is marginally weaker than its defense (0.327).

Both models reproduced these two results exactly when asked directly. The divergence
came on the third question, which asked which single player should be developed, and in
which stat, to have the biggest impact on the team's weaker unit. Gemini engaged with
the question directly and recommended developing Emma Muchnick's assists. ChatGPT
instead repeated its earlier Guzik-vs-Lahah comparison from a prior question and never
named a specific stat, effectively not answering what was asked.

I validated both models' implied recommendations with a simulation: increasing each
eligible player's points-per-game by a fixed amount, one player at a time, and
recomputing the team offense average. The simulation showed that improving Guzik's
scoring, already the team's maximum under min-max normalization, actually lowers the
team offense average, while improving any non-maximum player, Muchnick included, raises
it. ChatGPT's original recommendation (develop the top scorer further) was therefore not
just a weaker answer, it was directly contradicted by the formula it was given.

I then re-ran the same question on ChatGPT with a refined prompt that pointed it to the
correct formula (Offense/Defense Balance rather than Game Changer Score) and asked it to
show the calculation behind its answer, without revealing the correct outcome. This
refined prompt fully corrected the failure: ChatGPT correctly identified that any
eligible player except Guzik ties for the largest improvement to the team offense
average, and explained why Guzik's improvement does not help, since she is already the
normalization maximum. It made one minor error, using 13 eligible players instead of the
correct 18, which changed the exact size of the improvement but not the direction or
conclusion. This refined answer was, in fact, more mathematically transparent than
Gemini's original response, since it explicitly surfaced and explained the tie between
non-max players rather than picking one player without acknowledging that the formula
does not distinguish between them.

## Overall Reflection

Across both phases, direct lookups and simple aggregations over the small, fully
provided dataset were answered reliably by both models: 8 of 9 such questions were
correct, with the one clean miss (ChatGPT's `sh%`/`sog%` confusion) delivered with no
less confidence than a right answer. Reliability dropped noticeably once a question
required combining an already-established fact with a new constraint: ChatGPT had
correctly identified offense as the team's weaker unit one question earlier, but did not
carry that fact forward when asked to act on it, defaulting instead to a previous
comparison rather than engaging with the new question.

Based on this experiment, I would trust an LLM with direct factual retrieval and with
applying an explicitly defined formula to a small dataset, both models matched Python
ground truth exactly whenever the question mapped onto a single, well-specified
computation. I would not trust a model's synthesis or advisory reasoning without
independent validation: the strongest and most convincing-sounding recommendation in
this project (ChatGPT's original suggestion to further develop the team's top scorer)
turned out to be verifiably wrong once checked by simulation against the same formula it
claimed to be using. Confidence in tone was not a reliable signal of correctness in
either phase. At the same time, the project showed that this kind of failure is not
necessarily permanent: a modest prompt refinement, pointing the model to the correct
formula and requiring it to show its work rather than just state a conclusion, was
enough to turn a wrong, confidently stated answer into a correct and well-explained one
on the very next attempt.
