import unittest
from demo import analyze


class AnalyzeTest(unittest.TestCase):
    def test_protects_quiet_tenant(self):
        out = analyze({"limit":2,"requests":[[0,"a",10],[0,"a",10],[1,"b",2]]})
        self.assertEqual(out["shared"]["b"]["rejected"], 1)
        self.assertEqual(out["isolated"]["b"]["accepted"], 1)

    def test_slot_released_at_boundary(self):
        out = analyze({"limit":1,"requests":[[0,"a",1],[1,"a",1]]})
        self.assertEqual(out["shared"]["a"]["accepted"], 2)

    def test_reject_out_of_order(self):
        with self.assertRaises(ValueError):
            analyze({"limit":1,"requests":[[1,"a",1],[0,"a",1]]})
