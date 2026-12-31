# SPDX-License-Identifier: Apache-2.0
"""Check the arithmetic of hypothetical ethical choices, not their empirical premises."""

import unittest
from fractions import Fraction
from itertools import combinations_with_replacement, permutations, product
from math import factorial


HALF = Fraction(1, 2)


def expectation(lottery, measure):
    """Each branch pairs a probability with one severe-event bit per subject."""
    return sum(probability * measure(bits) for probability, bits in lottery)


def risks(lottery):
    n = len(lottery[0][1])
    return tuple(expectation(lottery, lambda bits: bits[i]) for i in range(n))


def symmetrize(lottery):
    # Repeated bit vectors retain their multiplicity under label permutations.
    return [(p / factorial(len(bits)), permuted)
            for p, bits in lottery for permuted in permutations(bits)]


class EthicalExamples(unittest.TestCase):
    def test_equal_individual_risks_hide_joint_risk(self):
        together = [(HALF, (1, 1)), (HALF, (0, 0))]
        apart = [(HALF, (1, 0)), (HALF, (0, 1))]
        for lottery in (together, apart):
            self.assertEqual(risks(lottery), (HALF, HALF))
            self.assertEqual(expectation(lottery, sum), 1)
        self.assertEqual(expectation(together, any), HALF)
        self.assertEqual(expectation(apart, any), 1)
        self.assertEqual(expectation(together, all), HALF)
        self.assertEqual(expectation(apart, all), 0)

    def test_symmetrization_preserves_count_and_equalizes_risk(self):
        outcomes = product((0, 1), repeat=3)
        for pair in combinations_with_replacement(outcomes, 2):
            with self.subTest(pair=pair):
                lottery = [(HALF, bits) for bits in pair]
                shuffled = symmetrize(lottery)
                count = expectation(lottery, sum)
                self.assertEqual(sum(p for p, _ in shuffled), 1)
                self.assertEqual(expectation(shuffled, sum), count)
                self.assertEqual(risks(shuffled), (count / 3,) * 3)

    def test_count_and_worst_individual_risk_rank_differently(self):
        a = [(Fraction(1), (1, 0))]
        mirror = [(Fraction(1), (0, 1))]
        b = [(Fraction(3, 5), (1, 1)), (Fraction(2, 5), (0, 0))]
        mixed = symmetrize(a)
        self.assertLess(expectation(a, sum), expectation(b, sum))
        self.assertEqual(expectation(a, sum), expectation(mixed, sum))
        # Both pure assignments lose to B by maximum risk. Their fair mix wins.
        for assignment in (a, mirror):
            self.assertGreater(max(risks(assignment)), max(risks(b)))
        self.assertLess(max(risks(mixed)), max(risks(b)))

    def test_precaution_break_even_and_belief_ranges(self):
        cost, conditional_benefit = Fraction(1, 20), Fraction(2, 5)

        def net_benefit(belief):
            return belief * conditional_benefit - cost

        threshold = cost / conditional_benefit
        self.assertEqual(threshold, Fraction(1, 8))
        self.assertEqual(net_benefit(threshold), 0)
        # Net benefit is affine, so its extrema occur at the endpoints.
        robust = (Fraction(1, 5), HALF)
        uncertain = (Fraction(1, 20), Fraction(1, 5))
        self.assertGreater(min(map(net_benefit, robust)), 0)
        self.assertLess(net_benefit(uncertain[0]), 0)
        self.assertGreater(net_benefit(uncertain[1]), 0)

    def test_rescaling_one_theory_reverses_an_uncalibrated_mean(self):
        def mean_difference(scale):
            return HALF * 2 + HALF * (-1 * scale)

        self.assertGreater(mean_difference(1), 0)
        self.assertLess(mean_difference(3), 0)


if __name__ == "__main__":
    unittest.main()
