# SPDX-License-Identifier: Apache-2.0
"""Keep the reader's derivation and the auditable support graph in sync."""

import json
import re
import unittest
from graphlib import TopologicalSorter
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]


class ArgumentDependencies(unittest.TestCase):
    def test_support_is_consistent_and_acyclic(self):
        graph = json.loads((ROOT / "argument.json").read_text(encoding="utf-8"))
        audit = json.loads((ROOT / "claim-audit.json").read_text(encoding="utf-8"))
        prose = (ROOT / "derivation.md").read_text(encoding="utf-8")
        ids = [node["id"] for node in graph["nodes"]]
        self.assertEqual(len(ids), len(set(ids)))
        self.assertCountEqual(ids, [c["id"] for c in audit["claims"]])
        self.assertCountEqual(ids, re.findall(r"^\*\*([PIC]\d+)\b", prose, re.M))

        supports = {edge["to"]: edge["from"] for edge in graph["edges"]
                    if edge["relation"] == "supports"}
        self.assertEqual(len(supports), len(graph["edges"]))
        self.assertEqual(set(TopologicalSorter(supports).static_order()), set(ids))
        for claim in audit["claims"]:
            with self.subTest(claim=claim["id"]):
                self.assertCountEqual(claim["dependencies"], supports.get(claim["id"], []))

        sketch = re.findall(r"^([PIC]\d+(?: \+ [PIC]\d+)*) -> ([PIC]\d+)$", prose, re.M)
        self.assertCountEqual([(target, sorted(group.split(" + "))) for group, target in sketch],
                              [(target, sorted(group)) for target, group in supports.items()])

    def test_bibliography_links_resolve(self):
        bib = (ROOT / "references.bib").read_text(encoding="utf-8")
        keys = re.findall(r"^@\w+\{([^,]+),", bib, re.M)
        self.assertEqual(len(keys), len(set(keys)))
        audit = json.loads((ROOT / "claim-audit.json").read_text(encoding="utf-8"))
        for claim in audit["claims"]:
            for link in claim["source_links"]:
                if link["kind"] == "bibliography":
                    self.assertIn(link["id"], keys, claim["id"])
