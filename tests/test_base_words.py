"""The judge must be able to return every verdict (see BASE_WORDS_TEST_PLAN.md)."""
import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "scripts"))
import base_words as bw  # noqa: E402


def cap(seed, food, start, crowd, level, prev=None):
    return dict(seed=str(seed), food=food, start=str(start), crowd=crowd, low="50",
                mean_q3=str(prev or level), mean_q4=str(level))


def capacity(good):
    rows = []
    for s in range(12):
        half = 50 if s < good else 90
        rows += [cap(s, "normal", 50, "off", 100), cap(s, "normal", 12000, "off", 95), cap(s, "half", 50, "off", half),
                 cap(s, "normal", 50, "on", 100), cap(s, "half", 50, "on", 95)]
    return bw.judge_capacity(rows)


def sel(seed, trait, waves, share, final=800, kc=1, ko=50):
    return dict(seed=str(seed), trait=trait, waves=waves, share=str(share), final=str(final), hits_carriers="100",
                killed_carriers=str(kc), hits_others="100", killed_others=str(ko))


def selection(wins, mark_wins=6, dead=0, kc=1):
    rows = []
    for s in range(12):
        rows.append(sel(s, "shield", "on", 1.0 if s < wins else 0.5, 0 if s >= 12 - dead else 800, kc))
        rows.append(sel(s, "shield", "off", 0.5))
        rows.append(sel(s, "mark", "on", 1.0 if s < mark_wins else 0.0))
    return bw.judge_selection(rows)


class Judge(unittest.TestCase):
    def test_capacity(self):
        self.assertEqual([capacity(n)["verdict"] for n in (12, 10, 9, 7, 6, 0)],
                         ["PASS", "PASS", "UNCLEAR", "UNCLEAR", "FAIL", "FAIL"])
        self.assertEqual(capacity(12)["rule_sets_level"], 12)

    def test_capacity_drift_and_start(self):
        rows = [cap(1, "normal", 50, "off", 100, 80), cap(1, "normal", 12000, "off", 80), cap(1, "half", 50, "off", 50),
                cap(1, "normal", 50, "on", 100), cap(1, "half", 50, "on", 80)]
        row = bw.judge_capacity(rows)["table"][0]
        self.assertEqual((row["settles"], row["start_ok"], row["food_ok"], row["yes"]), (False, False, True, False))

    def test_selection(self):
        self.assertEqual([selection(n)["verdict"] for n in (12, 10, 9, 7, 6, 0)],
                         ["PASS", "PASS", "UNCLEAR", "UNCLEAR", "FAIL", "FAIL"])
        self.assertEqual(selection(12, mark_wins=9)["verdict"], "UNCLEAR")
        self.assertEqual(selection(0, dead=3)["verdict"], "UNCLEAR")
        self.assertEqual(selection(0, kc=90)["verdict"], "UNCLEAR")


if __name__ == "__main__":
    unittest.main()
