## Phase B: Metric Definitions

### Game Changer Score (primary — single-player judgment)
Eligibility: players with `gp >= 10` (excludes small-sample players).

For each eligible player, compute per-game rates:
`g_rate = g/gp`, `A_rate = A/gp`, `GB_rate = GB/gp`, `ct_rate = ct/gp`, `dc_rate = dc/gp`

Min-max normalize each rate across eligible players (0 to 1 scale).

`game_changer_score = 0.30 * g_norm + 0.20 * A_norm + 0.20 * GB_norm + 0.15 * ct_norm + 0.15 * dc_norm`

Weights reflect scoring as the primary value driver, assists and ground balls as
equally important secondary contributions, and caused turnovers / draw controls
as smaller but real defensive/possession contributions.

### Offense/Defense Balance (secondary — team-level judgment)
Same eligibility (`gp >= 10`).

`off_rate = pts/gp`, normalized to `off_norm` (0 to 1)
`def_rate = (GB + ct + dc)/gp`, normalized to `def_norm` (0 to 1)

Team offense strength = mean(`off_norm`) across eligible players
Team defense strength = mean(`def_norm`) across eligible players

The unit with the lower team average is treated as the team's relatively
weaker unit for the "offense or defense" coaching question.

### Ground truth results (from `derived_metrics.py`)
- Top Game Changer: Guzik, Molly (score = 0.577)
- Team offense strength: 0.303 | Team defense strength: 0.327 (offense marginally weaker — thin margin)