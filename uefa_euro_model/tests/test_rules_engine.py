import unittest

from src.rules.rules_engine import RulesEngine, TeamStanding


RULES = {
    "best_third_place_order": [
        "points",
        "goal_difference",
        "goals_scored",
        "wins",
        "disciplinary_points",
        "qualifying_ranking_or_lots",
    ],
    "round_of_16_mapping": {
        "ABCD": [],
        "ABCE": [],
        "ABCF": [],
        "ABDE": [],
        "ABDF": [],
        "ABEF": [],
        "ACDE": [],
        "ACDF": [],
        "ACEF": [],
        "ADEF": [],
        "BCDE": [],
        "BCDF": [],
        "BCEF": [],
        "BDEF": [],
        "CDEF": [],
    },
}


class TestRulesEngine(unittest.TestCase):
    def setUp(self):
        self.engine = RulesEngine(RULES)

    def test_group_ranking(self):
        standings = [
            TeamStanding("A", 4, 0, 2, 1),
            TeamStanding("B", 6, 3, 5, 2),
            TeamStanding("C", 4, -1, 1, 1),
            TeamStanding("D", 1, -2, 0, 0),
        ]
        ranked = self.engine.rank_group_table(standings)
        self.assertEqual([t.team_id for t in ranked], ["B", "A", "C", "D"])

    def test_best_third_ranking(self):
        third = [
            TeamStanding("T1", 4, 0, 3, 1, disciplinary_points=3, qualifying_rank=10),
            TeamStanding("T2", 4, 0, 2, 1, disciplinary_points=1, qualifying_rank=20),
            TeamStanding("T3", 3, 0, 2, 1, disciplinary_points=1, qualifying_rank=5),
        ]
        ranked = self.engine.rank_best_third(third)
        self.assertEqual([t.team_id for t in ranked], ["T1", "T2", "T3"])

    def test_r16_mapping_validation(self):
        self.engine.validate_r16_table()


if __name__ == "__main__":
    unittest.main()
