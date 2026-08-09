# Task_05_Descriptive_Stats

Testing whether ChatGPT and Gemini can be trusted to reason about a small, real dataset —
first on factual questions (Phase A), then on defined judgment metrics (Phase B) —
validated against ground truth computed independently in Python.

## Dataset

2026 Syracuse University Women's Lacrosse player season statistics (33 players).

Source: https://cuse.com/sports/womens-lacrosse/stats/2026

The dataset file is **not included in this repository**. To reproduce this work:
1. Visit the source URL above.
2. Save the player stats table as a CSV named `su_wlax_2026_player_stats_exact_headers.csv`
   in the repo root, with column headers matching the site exactly:
   `#, Player, gp-gs, g, A, pts, sh, sh%, sog, sog%, gwg, FPG, FPS, GB, to, ct, dc, fouls, RC-YC-GC`

## Reproducing the ground truth

```
pip install pandas
python ground_truth.py      # Phase A: descriptive stats, leaders, tie checks
python metrics.py           # Phase B: Game Changer Score, Offense/Defense Balance, simulation
```

Both scripts split the compound `gp-gs` and `RC-YC-GC` columns internally — no manual
preprocessing needed beyond saving the CSV as described above.

## Structure

| File | Contents |
|---|---|
| `ground_truth.py` | Phase A ground truth: team totals, per-column stats, category leaders, tie checks |
| `metrics_defination.md` | Phase B metric formulas: Game Changer Score, Offense/Defense Balance |
| `metrics.py` | Phase B ground truth: computes both metrics + simulates player-improvement impact |
| `prompt_response_log_phase_a.md` | Phase A questions, both models' answers, verdicts |
| `prompt_response_log_phase_b.md` | Phase B questions, both models' answers, verdicts |
| `reflections.md` | Answers to the assignment's Phase A and Phase B research questions |

## Summary

Phase A: 5 factual questions, tested on ChatGPT 5.1 and Gemini 3.6 Flash. 9 of 10 answers
correct. The one error (ChatGPT) confused two similarly-named columns (`sh%` vs `sog%`)
and reported it with full confidence.

Phase B: 3 judgment questions built on explicitly-defined metrics. 5 of 6 answers correct.
The key finding: ChatGPT recommended developing the team's top scorer to improve the
team's weaker offensive unit — a recommendation disproven by simulation, since that player
is already the maximum under min-max normalization and further improvement actually lowers
the team average. Gemini's recommendation (a different player) was simulation-verified as
directionally correct, though not uniquely justified since several players tie under the
formula.

Full question-by-question detail is in the prompt-response logs; full analysis of both
phases' research questions is in `reflections.md`.
