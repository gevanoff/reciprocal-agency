"""Exact toy counterexamples to sufficiency and invariance claims.

All variables are ordinary numbers or labels. These tests model neither
experiencing subjects nor experiments on them.
"""
from fractions import Fraction
from itertools import product
import math
import unittest


def entropy(distribution):
    return -sum(p * math.log2(p) for p in distribution if p)


def sign(value):
    return (value > 0) - (value < 0)


class PhysicalEthicsCounterexamples(unittest.TestCase):
    def test_causal_deadline(self):
        injury_time, first_warning = 10, 12
        # Fixed fixture: the only prevention path depends on this warning.
        def injury_occurs(respond, warning_time):
            return not (respond and warning_time < injury_time)

        self.assertTrue(injury_occurs(True, first_warning))
        self.assertTrue(injury_occurs(False, first_warning))
        self.assertFalse(injury_occurs(True, 8))

    def test_distinct_certain_states_same_entropy(self):
        functional, broken = (1, 0), (0, 1)
        self.assertNotEqual(functional, broken)
        self.assertEqual(entropy(functional), entropy(broken))
        self.assertEqual(entropy(functional), 0)

    def test_selection_margin_can_change_with_relatedness(self):
        b, c = Fraction(2, 5), Fraction(1, 10)
        self.assertEqual(Fraction(1, 2) * b - c, Fraction(1, 10))
        self.assertEqual(0 * b - c, -Fraction(1, 10))

    def test_reward_coordinate_sign_flips_without_preference_change(self):
        before = (-2, -1)
        after = tuple(r + 3 for r in before)
        self.assertEqual(tuple(map(sign, before)), (-1, -1))
        self.assertEqual(tuple(map(sign, after)), (1, 1))
        self.assertEqual(before.index(max(before)), after.index(max(after)))

    def test_affine_fixed_horizon_order_preserved(self):
        trajectories = list(product(range(-2, 3), repeat=2))
        for a, b in product((1, 2, 3), (-3, 0, 3)):
            returns = [sum(t) for t in trajectories]
            mapped = [sum(a * r + b for r in t) for t in trajectories]
            for i, j in product(range(len(returns)), repeat=2):
                self.assertEqual(sign(returns[i] - returns[j]),
                                 sign(mapped[i] - mapped[j]))

    def test_constant_step_offset_requires_horizon_assumption(self):
        short, long = (1,), (0, 0)
        self.assertGreater(sum(short), sum(long))
        self.assertLess(sum(r + 2 for r in short),
                        sum(r + 2 for r in long))

    def test_report_suppression_and_condition_removal_are_distinct(self):
        cleared, masked = (0, 1), (1, 0)
        self.assertNotEqual(cleared[0], masked[0])
        self.assertEqual(math.prod(cleared), math.prod(masked))

    def test_self_interest_and_equal_weight_differ_without_leverage(self):
        rescue, disregard = (-1, 0), (0, -10)
        self.assertLess(rescue[0], disregard[0])
        self.assertGreater(sum(rescue), sum(disregard))

    def test_aggregation_reversal_preserves_individual_ordering(self):
        a, b = (2, -1), (0, 0)
        def scale(v):
            return (v[0], 3 * v[1])
        self.assertGreater(sum(a), sum(b))
        self.assertLess(sum(scale(a)), sum(scale(b)))
        self.assertEqual(tuple(sign(x-y) for x, y in zip(a, b)),
                         tuple(sign(x-y) for x, y in zip(scale(a), scale(b))))

    def test_output_count_is_not_process_count(self):
        one = (("p1", "message"), ("p1", "message"))
        two = (("p1", "message"), ("p2", "message"))
        self.assertEqual(tuple(msg for _, msg in one),
                         tuple(msg for _, msg in two))
        self.assertNotEqual(len({pid for pid, _ in one}),
                            len({pid for pid, _ in two}))


if __name__ == "__main__":
    unittest.main()
