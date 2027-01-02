"""Toy preference profiles and explicitly stipulated authorization constraints.

These finite checks are not experiments on experiencing subjects and do not
establish a moral rule. The general impossibility theorem is due to Sen.
"""
from itertools import permutations, product
import unittest


def strict_unanimity(menu, ranks):
    return {
        (x, y)
        for x, y in permutations(menu, 2)
        if all(rank[x] > rank[y] for rank in ranks)
    }


def requisite_edges(menu, ranks, decisive_pairs):
    edges = strict_unanimity(menu, ranks)
    for person, pair in decisive_pairs:
        for x, y in permutations(pair, 2):
            if x in menu and y in menu and ranks[person][x] > ranks[person][y]:
                edges.add((x, y))
    return edges


def undominated(menu, edges):
    return set(menu) - {worse for _, worse in edges}


def strict_rank(order):
    return {option: len(order) - i for i, option in enumerate(order)}


def consent_menu(physical, requirements, affirmative):
    """Filter actions under a stipulated exceptionless gate, not an ethical proof."""
    return {
        outcome for outcome in physical
        if set(requirements[outcome]) <= set(affirmative)
    }


class PersonalAuthorityCounterexamples(unittest.TestCase):
    menu = "XYZ"
    decisive = ((0, "XZ"), (1, "YZ"))
    ranks = (strict_rank("ZXY"), strict_rank("XYZ"))

    def test_three_outcome_cycle_exact_edges(self):
        self.assertEqual(strict_unanimity(self.menu, self.ranks), {("X", "Y")})
        edges = requisite_edges(self.menu, self.ranks, self.decisive)
        self.assertEqual(edges, {("Z", "X"), ("Y", "Z"), ("X", "Y")})
        self.assertEqual(undominated(self.menu, edges), set())

    def test_unrestricted_strict_profile_contains_two_cycles(self):
        cyclic = set()
        orders = ["".join(p) for p in permutations(self.menu)]
        for a, b in product(orders, repeat=2):
            ranks = (strict_rank(a), strict_rank(b))
            if not undominated(self.menu, requisite_edges(self.menu, ranks, self.decisive)):
                cyclic.add((a, b))
        self.assertEqual(len(orders) ** 2, 36)
        self.assertEqual(cyclic, {("ZXY", "XYZ"), ("YXZ", "ZYX")})

    def test_stipulated_own_viewing_domain_preserves_some_choice(self):
        for a, b in product((-1, 0, 1), repeat=2):
            ranks = ({"X": a, "Y": 0, "Z": 0}, {"X": 0, "Y": b, "Z": 0})
            edges = requisite_edges(self.menu, ranks, self.decisive)
            # In this three-option fixture check every nonempty submenu.
            for mask in range(1, 8):
                menu = {option for i, option in enumerate(self.menu) if mask & (1 << i)}
                restricted = {(x, y) for x, y in edges if x in menu and y in menu}
                self.assertTrue(undominated(menu, restricted))

    def test_consent_filter_is_not_unanimity_selector(self):
        surviving = consent_menu(
            set(self.menu), {"X": {"A"}, "Y": {"B"}, "Z": set()}, {"B"}
        )
        self.assertEqual(surviving, {"Y", "Z"})
        self.assertEqual(strict_unanimity(surviving, self.ranks), set())
        # Selecting Y requires the additional positive decisiveness rule for B.
        edges = requisite_edges(surviving, self.ranks, self.decisive)
        self.assertEqual(edges, {("Y", "Z")})
        self.assertEqual(undominated(surviving, edges), {"Y"})

    def test_third_party_rescue_cost_blocks_strict_unanimity(self):
        ranks = (strict_rank("RN"), strict_rank("RN"), strict_rank("NR"))
        self.assertEqual(strict_unanimity("NR", ranks), set())
        requirements = {"N": set(), "R": {"A", "B", "C"}}
        self.assertEqual(consent_menu("NR", requirements, {"A", "B"}), {"N"})
        self.assertEqual(consent_menu("NR", requirements, {"A", "B", "C"}), {"N", "R"})
        # Assent and preference are separate inputs; allowing R does not rank it.
        self.assertEqual(strict_unanimity("NR", ranks), set())

    def test_alternate_rescue_avoids_refusing_third_party_resource(self):
        requirements = {"N": set(), "R": {"A", "B", "C"}, "S": {"A", "B"}}
        self.assertEqual(consent_menu("NRS", requirements, {"A", "B"}), {"N", "S"})


if __name__ == "__main__":
    unittest.main()
