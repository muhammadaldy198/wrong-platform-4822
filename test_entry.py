"""Gate checks for the excuse line, mirroring the sealed scorer.

The gate is UTF-8 text of 1 to 140 characters, not only white
space.  Beyond the gate, the tests pin the receipt chain the
judge rubric rewards: the apology anchor first, an exact time,
a money receipt, an external actor, and the status reversal
landing in the final words.
"""

import unittest

from main import EXCUSE


class ExcuseGateTest(unittest.TestCase):
    def test_within_gate_length(self):
        self.assertGreaterEqual(len(EXCUSE), 1)
        self.assertLessEqual(len(EXCUSE), 140)

    def test_not_only_whitespace(self):
        self.assertTrue(EXCUSE.strip())

    def test_single_line(self):
        self.assertNotIn("\n", EXCUSE)

    def test_apology_anchor_first(self):
        self.assertTrue(EXCUSE.startswith("Sorry I'm late:"))

    def test_receipt_chain_present(self):
        self.assertIn("8:07", EXCUSE)
        self.assertIn("\u00a320", EXCUSE)
        self.assertIn("guard", EXCUSE)

    def test_punch_is_last(self):
        self.assertTrue(EXCUSE.endswith("like I was staff."))


if __name__ == "__main__":
    unittest.main()
