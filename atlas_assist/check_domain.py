import unittest

from domain import analyse, EXAMPLE


class EvidenceTests(unittest.TestCase):
    def test_simulated_and_proposed(self):
        result = analyse(EXAMPLE)
        self.assertEqual(result["without_consistent_real_pass_record"], [1, 2])
        self.assertEqual(len(result["issues"]), 1)
        self.assertEqual(len(result["issues"][0]["review"]), 2)

    def test_current_and_missing_references(self):
        row = {**EXAMPLE["checks"][0], "basis": "real_run", "revision": "revision-B"}
        result = analyse({**EXAMPLE, "checks": [row]})
        self.assertFalse(result["issues"])
        self.assertFalse(result["without_consistent_real_pass_record"])
        row["evidence_ref"] = " "
        self.assertTrue(analyse({**EXAMPLE, "checks": [row]})["issues"])

    def test_duplicate_source_claims(self):
        row = {**EXAMPLE["checks"][1], "reported": "passed", "basis": "source"}
        result = analyse({**EXAMPLE, "checks": [row, row]})
        self.assertEqual(len(result["issues"]), 2)
        self.assertEqual(result["without_consistent_real_pass_record"], [1, 2])

    def test_observed_failure_is_not_a_pass(self):
        row = {**EXAMPLE["checks"][0], "basis": "real_run", "revision": "revision-B",
               "reported": "failed"}
        result = analyse({**EXAMPLE, "checks": [row]})
        self.assertFalse(result["issues"])
        self.assertEqual(result["without_consistent_real_pass_record"], [1])
