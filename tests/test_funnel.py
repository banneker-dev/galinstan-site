import pathlib
import sys
import tempfile
import unittest

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1] / "tools"))
import funnel  # noqa: E402

TRACKER = """# galinstan-funnel/1
date,bank,stage,channel,note
2026-12-07,Bank A,reading_sent,cold,
2026-12-08,Bank B,reading_sent,warm,
2026-12-09,Bank A,reply,cold,
2026-12-10,Bank A,reading_sent,cold,sent again
2026-12-15,Bank A,call,cold,
2026-12-16,Bank B,lost,warm,
"""


class FunnelTest(unittest.TestCase):
    def run_on(self, text):
        with tempfile.TemporaryDirectory() as d:
            p = pathlib.Path(d) / "t.csv"
            p.write_text(text)
            return funnel.read(p)

    def test_counts_each_bank_once_per_stage(self):
        rows, problems = self.run_on(TRACKER)
        self.assertEqual(problems, [])
        f = funnel.build(rows)
        self.assertEqual(f["totals"]["reading_sent"], 2)
        self.assertEqual(f["totals"]["call"], 1)
        self.assertEqual(f["steps"][1], {"from": "reading_sent", "to": "reply", "banks": 2, "moved": 1, "share": 0.5})
        self.assertEqual(f["weeks"]["2026-12-07"]["reading_sent"], 2)
        self.assertEqual(f["weeks"]["2026-12-14"], {"call": 1, "lost": 1})
        self.assertIn("| reading sent | reply | 2 | 1 | 50% |", funnel.render(f, "t.csv"))

    def test_a_site_request_comes_before_the_reading(self):
        rows, problems = self.run_on("# galinstan-funnel/1\ndate,bank,stage,channel,note\n"
                                     "2026-12-14,Bank C,request,site,\n2026-12-14,Bank C,reading_sent,site,\n"
                                     "2026-12-15,Bank D,request,site,\n2026-12-15,Bank E,reading_sent,cold,\n")
        self.assertEqual(problems, [])
        f = funnel.build(rows)
        self.assertEqual(f["steps"][0], {"from": "request", "to": "reading_sent", "banks": 2, "moved": 1, "share": 0.5})
        self.assertEqual(f["totals"]["reading_sent"], 2)

    def test_bad_rows_are_named(self):
        rows, problems = self.run_on("# galinstan-funnel/1\ndate,bank,stage,channel,note\n"
                                     "2026-13-01,A,reply,cold,\n2026-12-01,A,maybe,cold,\n2026-12-01,A,reply,tv,\n")
        self.assertEqual(rows, [])
        self.assertEqual(len(problems), 3)
        self.assertTrue(self.run_on("date,bank\n")[1][0].endswith("# galinstan-funnel/1"))


if __name__ == "__main__":
    unittest.main()
