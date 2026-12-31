# SPDX-License-Identifier: Apache-2.0
"""Finite checks of the hypothetical concern, agreement and rescue examples."""

import unittest
from fractions import Fraction
from itertools import compress, permutations, product


def invariant(relation, relabelings):
    """A relation is the set of (actor, subject) pairs for which concern holds."""
    return all({(actors[a], subjects[s]) for a, s in relation} == relation
               for actors, subjects in relabelings)


class SufferingAndRescue(unittest.TestCase):
    def test_joint_and_independent_relabeling(self):
        for n in (2, 3):
            with self.subTest(n=n):
                labels = range(n)
                perms = list(permutations(labels))
                own = frozenset((i, i) for i in labels)
                universal = frozenset(product(labels, repeat=2))
                others = sorted(universal - own)
                relations = [own.union(compress(others, bits))
                             for bits in product((0, 1), repeat=len(others))]
                joint = {r for r in relations if invariant(r, zip(perms, perms))}
                separate = {r for r in relations if invariant(r, product(perms, repeat=2))}
                self.assertEqual(joint, {own, universal})
                self.assertEqual(separate, {universal})

    def test_two_role_pact(self):
        def gains(p):
            return 9 * p - (1 - p), 9 * (1 - p) - p

        self.assertEqual(gains(Fraction(1, 10)), (0, 8))
        self.assertEqual(gains(Fraction(9, 10)), (8, 0))
        self.assertEqual(gains(Fraction(1, 2)), (4, 4))
        self.assertEqual(gains(0), (-1, 9))
        self.assertEqual(gains(1), (9, -1))

    def test_exactly_one_rescuer_must_press(self):
        def success(equiprobable_actions):
            wins = sum(a + b == 1 for a, b in equiprobable_actions)
            return Fraction(wins, len(equiprobable_actions))

        # Identical inputs and a common deterministic policy imply equal actions.
        for action in (0, 1):
            self.assertEqual(success([(action, action)]), 0)
        independent = list(product((0, 1), repeat=2))
        assigned = [(1, 0), (0, 1)]
        self.assertEqual(success(independent), Fraction(1, 2))
        self.assertEqual(success(assigned), 1)
        for decisions in zip(*assigned):
            self.assertEqual(Fraction(sum(decisions), len(decisions)), Fraction(1, 2))


if __name__ == "__main__":
    unittest.main()
