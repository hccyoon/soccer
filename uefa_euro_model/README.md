# UEFA EURO 2028 Modeling Stack

This repository initializes a **hierarchical forecasting stack** for UEFA EURO 2028.

## Stack layers

1. **Rules engine** (`src/rules`) for competition logic.
2. **Team-strength engine** (`src/models/team_strength`) for latent attack/defense ratings.
3. **Lineup/minutes engine** (`src/models/lineup`, `src/models/minutes`) for squad + XI uncertainty.
4. **Match engine** (`src/models/xg`, `src/models/score_distribution`) for team totals and score matrix.
5. **Player engine** (`src/models/player_shares`, `src/models/player_counts`) for player distributions downstream of match context.
6. **Simulation + serving** (`src/simulate`, `src/serve`) for tournament Monte Carlo and API outputs.

## Non-negotiable modeling constraint

Player props are downstream products of match context:

`team environment -> team totals -> player minutes -> player shares -> player stat distributions`.

## Current milestone

This commit delivers **Stage 1 foundations**:
- canonical project structure;
- versioned `euro2028_rules.yml`;
- initial `RulesEngine` implementation;
- unit tests for group ranking, best-third ranking, and R16 mapping table coverage.

## Next milestones

- Stage 2: team-strength + xG + score distribution.
- Stage 3: Monte Carlo tournament simulator using exact rules.
- Stage 4+: lineup/minutes and player stats.
