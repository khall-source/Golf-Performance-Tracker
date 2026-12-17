import unittest
from RoundService.golf_round import GolfRound
from RoundService.hole_stats import HoleStats


class TestGolfTracker(unittest.TestCase):

    def setUp(self):
        self.round = GolfRound("2026-12-17", "Golf Course")

        for i in range(1, 19):
            self.round.addHoleStats(i, 4, 4, True, True, 2)

    def test_total_score(self):
        self.assertEqual(self.round.calculateTotalScore(), 72)

    def test_total_putts(self):
        self.assertEqual(self.round.calculateTotalPutts(), 36)

    def test_gir(self):
        self.assertEqual(self.round.calculateGIR(), 18)

    def test_fairways_hit(self):
        self.assertEqual(self.round.calculateFairwaysHit(), 18)

    def test_invalid_hole(self):
        hole = HoleStats(19, 4, 4, True, True, 2)
        self.assertFalse(hole.validateStats())


if __name__ == "__main__":
    unittest.main()