"""Essential3 Study 1 sensitivity scenarios. Python 3.8+, standard library.

Default CSV: performance scenarios. --combined: joint missing-data stress tests.
--rounding: recompute the Day 56 calibration at the source rounding limits.
See Ulixa-performance.md for sources, assumptions and scope.
"""
import argparse
import csv
import itertools
from math import erfc, sqrt
from statistics import NormalDist
import sys
from typing import NamedTuple

NORMAL = NormalDist()
CRITICAL = NORMAL.inv_cdf(.975)


def z_from_p(p):
    return NORMAL.inv_cdf(1 - p / 2)


def p_proxy(effect, se):
    """Two-sided Gaussian tail conditional on fixed inputs. No refit."""
    return erfc(abs(effect / se) / sqrt(2))


class Endpoint(NamedTuple):
    contrast: float  # signed active minus placebo change, negative favors drug
    lower: float
    upper: float

    @property
    def width(self):
        return self.upper - self.lower


class Pair(NamedTuple):
    expanded: Endpoint
    functional: Endpoint

    @property
    def loss(self):
        return self.expanded.contrast - self.functional.contrast

    @property
    def ratio(self):
        return self.expanded.width / self.functional.width


# WO2024182677A1, Figure 15. Keep contrasts and intervals paired by visit.
E1 = {
    14: Pair(Endpoint(.0340, -1.79, 1.86), Endpoint(-.0668, -1.75, 1.62)),
    28: Pair(Endpoint(-1.1229, -2.97, .72), Endpoint(-1.4404, -3.15, .26)),
    42: Pair(Endpoint(-1.7731, -4.16, .61), Endpoint(-1.7417, -3.85, .36)),
    56: Pair(Endpoint(-1.5764, -3.60, .45), Endpoint(-1.8156, -3.57, -.07)),
}
PAIR = E1[56]
# AAN 2026 Study 1 poster, then 2025-10-16 8-K. Use positive benefits below.
EARLY = Endpoint(-2.57, -3.62, -1.53)
LATE = round(3.4 - 1.9, 1)
LATE_P = .0049
LATE_SE = LATE / z_from_p(LATE_P)
# Investor Day 2026, slide 35, ITT Day 56 sensitivity contrasts.
ITT = {
    'Observed MMRM': EARLY,
    'Copy reference': Endpoint(-2.12, -3.08, -1.16),
    'Baseline carried forward': Endpoint(-1.41, -2.29, -.52),
}


def performance():
    yield ('visit', 'scenario', 'mADL11_benefit', 'starting_SE_proxy',
           'assumed_loss', 'assumed_SE_ratio', 'scenario_benefit',
           'scenario_SE', 'conditional_normal_p', 'margin_above_positive_cutoff')
    for visit, benefit, se in [('Day 56', -EARLY.contrast, EARLY.width / (2 * CRITICAL)),
                               ('Mean Days 77 and 84', LATE, LATE_SE)]:
        def row(name, loss, ratio):
            b, s = benefit - loss, se * ratio
            return (visit, name, benefit, se, loss, ratio, b, s, p_proxy(b, s), b - CRITICAL*s)

        yield row('mADL11 normal approximation', 0, 1)
        for day, pair in E1.items():
            yield row('E1 Day %d paired' % day, pair.loss, pair.ratio)
        yield row('E1 Day 56 effect only', PAIR.loss, 1)
        yield row('E1 Day 56 width only', 0, PAIR.ratio)
        yield row('E1 Day 56 proportional loss', benefit * PAIR.loss / -PAIR.functional.contrast, PAIR.ratio)
        yield row('E1 Day 56 effect with 25% wider SE', PAIR.loss, 1.25)
        yield row('E1 Day 56 effect at positive cutoff', PAIR.loss, (benefit-PAIR.loss)/(CRITICAL*se))


def combined():
    """Hypothetical changes to the late contrast and SE, not ITT estimates."""
    yield ('Day56_ITT_analogy', 'assumed_share_of_relative_change', 'performance_assumption',
           'late_functional_benefit', 'assumed_performance_loss', 'scenario_benefit',
           'SE_at_positive_cutoff', 'SE_fixed_across_missing_data_methods',
           'conditional_p_fixed', 'SE_if_Day56_relative_CI_width_transfers',
           'conditional_p_width_transfer')
    ref = ITT['Observed MMRM']
    for label, anchor in ITT.items():
        for fraction in ([0] if anchor == ref else [.5, 1]):
            # Interpolate the relative change, not individual missing scores.
            b = LATE * (1 + fraction * (anchor.contrast / ref.contrast - 1))
            width = 1 + fraction * (anchor.width / ref.width - 1)
            for name, loss, ratio in [
                ('mADL11 only', 0, 1),
                *[('E1 Day %d absolute' % day, pair.loss, pair.ratio)
                  for day, pair in E1.items()],
                ('E1 Day 56 proportional', b * PAIR.loss / -PAIR.functional.contrast, PAIR.ratio),
            ]:
                effect, se = b - loss, LATE_SE * ratio
                yield (label, fraction, name, b, loss, effect, effect / CRITICAL,
                       se, p_proxy(effect, se), se*width, p_proxy(effect, se*width))


def rounding():
    """Corner stress only. Preserve dependence of late SE on the rounded effect."""
    yield ('metric', 'minimum_corner', 'maximum_corner')
    outcomes = []
    # Arm means ±.05 each, late p ±.00005, E1 contrasts ±.00005 each,
    # E1 CI limits ±.005 each. These are display tolerances, not uncertainty bounds.
    for signs in itertools.product((-1, 1), repeat=5):
        a, b, c, d, e = signs
        late = LATE + .1*a
        loss = PAIR.loss + .0001*b
        ratio = (PAIR.expanded.width + .01*c) / (PAIR.functional.width + .01*d)
        se = late / z_from_p(LATE_P + .00005*e) * ratio
        margin = late - loss - CRITICAL*se
        missing = (199 - 150) / 199  # absent active mITT patient-visits
        outcomes.append((p_proxy(late - loss, se), margin, margin / missing,
                         p_proxy(late - loss - .25*missing, se)))
    for name, column in zip(('paired_conditional_p', 'margin_points',
                             'legacy_shift_at_cutoff', 'legacy_p_at_shift_0.25'), zip(*outcomes)):
        yield (name, min(column), max(column))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    group = parser.add_mutually_exclusive_group()
    group.add_argument('--combined', action='store_true')
    group.add_argument('--rounding', action='store_true')
    args = parser.parse_args()
    rows = combined() if args.combined else rounding() if args.rounding else performance()
    writer = csv.writer(sys.stdout, lineterminator='\n')
    for row in rows:
        writer.writerow([format(x, '.9f') if isinstance(x, float) else x for x in row])


if __name__ == '__main__':
    main()
