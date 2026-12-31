"""Regression checks for the audit, including the two published CSVs."""
import math
from pathlib import Path
import subprocess
import sys
import unittest

import ulixa_performance as u


class AuditTests(unittest.TestCase):
    def test_source_signs_and_units(self):
        self.assertAlmostEqual(u.E1[42].loss, -.0314)
        self.assertAlmostEqual(u.E1[56].loss, .2392)
        self.assertAlmostEqual(u.E1[56].ratio, 4.05 / 3.50)
        self.assertAlmostEqual(u.LATE, 1.5)
        self.assertAlmostEqual(u.LATE_SE, .5331371)

    def test_normal_check_against_reported_results(self):
        self.assertAlmostEqual(u.p_proxy(2.57, 2.09 / 3.92), .0000014, delta=5e-8)
        self.assertAlmostEqual(u.p_proxy(u.LATE, u.LATE_SE), .0049)
        self.assertEqual(u.p_proxy(0, 1), 1)
        self.assertAlmostEqual(u.p_proxy(-1.96, 1), .05, places=5)

    def test_all_visit_pairs(self):
        rows = list(u.performance())[1:]
        paired = [r for r in rows if r[1].endswith('paired')]
        self.assertEqual(len(paired), 8)
        for row in paired:
            _, _, _, _, _, _, benefit, se, p, margin = row
            self.assertGreater(margin, 0)
            self.assertLess(p, .05)
            self.assertAlmostEqual(p, 2 * u.NORMAL.cdf(-abs(benefit / se)))
        self.assertAlmostEqual(paired[3][6], 2.3308)
        self.assertAlmostEqual(paired[-1][6], 1.2608)
        self.assertAlmostEqual(paired[-1][8], .040981709)
        for row in rows:
            if row[1].endswith('at positive cutoff'):
                self.assertAlmostEqual(row[8], .05)
                self.assertTrue(math.isclose(row[9], 0, abs_tol=1e-14))

    def test_combined_is_separate(self):
        rows = {r[:3]: r[3:] for r in list(u.combined())[1:]}
        self.assertEqual(len(rows), 30)
        cr = rows['Copy reference', 1, 'E1 Day 56 absolute']
        bocf = rows['Baseline carried forward', 1, 'E1 Day 56 absolute']
        self.assertAlmostEqual(cr[0], 1.5 * 2.12 / 2.57)
        self.assertAlmostEqual(cr[2], .998154086)
        self.assertAlmostEqual(bocf[2], .583757198)
        self.assertGreater(cr[5], .05)
        self.assertLess(rows['Copy reference', 1, 'E1 Day 42 absolute'][5], .05)
        half = rows['Copy reference', .5, 'E1 Day 56 proportional']
        self.assertGreater(half[5], .05)
        self.assertLess(half[7], .05)

    def test_rounding_can_flip_only_the_shifted_example(self):
        _, base, _, _, shifted = u.rounding()
        self.assertLess(base[2], .05)
        self.assertLess(shifted[1], .05)
        self.assertGreater(shifted[2], .05)

    def test_checked_in_csvs(self):
        script = Path(u.__file__)
        for name, options in [('Ulixa-performance.csv', []), ('Ulixa-combined.csv', ['--combined'])]:
            with self.subTest(name=name):
                output = subprocess.check_output([sys.executable, str(script), *options], text=True)
                self.assertEqual(output, script.with_name(name).read_text(encoding='utf8'))


if __name__ == '__main__':
    unittest.main()
