"""UEFA EURO rules engine (stage-1 foundation)."""

from __future__ import annotations

from dataclasses import dataclass
from itertools import combinations
from pathlib import Path
from typing import Dict, Iterable, List, Mapping, Sequence


@dataclass(frozen=True)
class TeamStanding:
    team_id: str
    points: int
    goal_difference: int
    goals_scored: int
    wins: int
    disciplinary_points: int = 0
    qualifying_rank: int = 999


class RulesEngine:
    """Deterministic rules helper for EURO group and bracket progression."""

    def __init__(self, rules: Mapping):
        self.rules = rules
        self.best_third_order = tuple(rules["best_third_place_order"])
        self.r16_mapping = dict(rules["round_of_16_mapping"])

    @classmethod
    def from_yaml(cls, path: str | Path) -> "RulesEngine":
        try:
            import yaml  # type: ignore
        except ModuleNotFoundError as exc:
            raise RuntimeError("PyYAML is required to load rules from .yml") from exc

        with Path(path).open("r", encoding="utf-8") as f:
            rules = yaml.safe_load(f)
        return cls(rules)

    def rank_group_table(self, standings: Sequence[TeamStanding]) -> List[TeamStanding]:
        """Ranks group teams by simplified global tie-break chain for stage-1."""

        return sorted(
            standings,
            key=lambda t: (
                t.points,
                t.goal_difference,
                t.goals_scored,
                t.wins,
                -t.disciplinary_points,
                -t.qualifying_rank,
            ),
            reverse=True,
        )

    def rank_best_third(self, third_placed: Sequence[TeamStanding]) -> List[TeamStanding]:
        """Ranks 3rd-placed teams according to configured criteria."""

        key_map = {
            "points": lambda t: t.points,
            "goal_difference": lambda t: t.goal_difference,
            "goals_scored": lambda t: t.goals_scored,
            "wins": lambda t: t.wins,
            "disciplinary_points": lambda t: -t.disciplinary_points,
            "qualifying_ranking_or_lots": lambda t: -t.qualifying_rank,
        }

        def sort_key(team: TeamStanding) -> tuple:
            return tuple(key_map[field](team) for field in self.best_third_order)

        return sorted(third_placed, key=sort_key, reverse=True)

    def r16_key(self, advanced_third_groups: Iterable[str]) -> str:
        key = "".join(sorted(advanced_third_groups))
        if key not in self.r16_mapping:
            raise ValueError(f"Unknown third-place combination: {key}")
        return key

    def r16_pairings(self, advanced_third_groups: Iterable[str]) -> List[str]:
        return list(self.r16_mapping[self.r16_key(advanced_third_groups)])

    def validate_r16_table(self) -> None:
        """Ensures all 15 valid four-group combinations are present."""

        expected = {"".join(c) for c in combinations("ABCDEF", 4)}
        observed = set(self.r16_mapping)
        missing = expected - observed
        extras = observed - expected
        if missing or extras:
            raise ValueError(
                f"Invalid R16 mapping table. Missing={sorted(missing)} Extras={sorted(extras)}"
            )
