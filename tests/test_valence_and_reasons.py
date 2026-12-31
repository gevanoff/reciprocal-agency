# SPDX-License-Identifier: Apache-2.0
"""Exact checks of the toy controllers in valence-and-reasons.md.

All quantities are synthetic. No input is a measure of felt experience.
"""

import unittest
from fractions import Fraction
from itertools import product


LEVELS = range(4)
ADVANTAGES = tuple(Fraction(i, 2) for i in range(-2, 3))


def choices(source, advantage, cost, *, set_v=None, set_m=None):
    """Return press decisions under direct, mediated and parallel control."""
    v = source if set_v is None else set_v
    # In the direct and parallel models M is an unused copy.
    m = v if set_m is None else set_m
    return tuple(weight * advantage > cost for weight in (v, m, source))


class ValenceAndReasons(unittest.TestCase):
    def test_ordinary_trials_including_reversals(self):
        trials = 0
        for source, delta, cost in product(LEVELS, ADVANTAGES, LEVELS):
            press = source * delta > cost
            self.assertEqual(choices(source, delta, cost), (press,) * 3)
            trials += 1
        self.assertEqual(trials, 80)
        self.assertEqual(choices(2, 1, 1), (True,) * 3)
        self.assertEqual(choices(2, -1, 1), (False,) * 3)
        self.assertEqual(choices(2, Fraction(1, 2), 1), (False,) * 3)

    def test_changing_v_alone_cannot_identify_mediation(self):
        for source, delta, cost, v in product(LEVELS, ADVANTAGES, LEVELS, LEVELS):
            direct, mediated, parallel = choices(source, delta, cost, set_v=v)
            self.assertEqual(direct, mediated)
            self.assertEqual(parallel, source * delta > cost)
        self.assertEqual(choices(2, 1, 1, set_v=0), (False, False, True))

    def test_clamp_sham_and_release(self):
        self.assertEqual(choices(2, 1, 1, set_m=0), (True, False, True))
        for source, delta, cost in product(LEVELS, ADVANTAGES, LEVELS):
            baseline = choices(source, delta, cost)
            self.assertEqual(choices(source, delta, cost, set_m=source), baseline)
            for m in LEVELS:
                direct, mediated, parallel = choices(source, delta, cost, set_m=m)
                self.assertEqual((direct, parallel), (baseline[0], baseline[2]))
                self.assertEqual(mediated, m * delta > cost)
            self.assertEqual(choices(source, delta, cost), baseline)
