"""Print the Essential3 Study 1 mITT composite scenarios as CSV (Python 3.8+)."""
import csv
from statistics import NormalDist
import sys

normal = NormalDist()
critical = normal.inv_cdf(.975)


def implied_se(effect, p):
    return effect / normal.inv_cdf(1 - p / 2)


def main():
    # Essential1 Day 56 paired endpoint specifications, rounded public estimates.
    loss = 1.81 - 1.57
    ratio = implied_se(1.57, .126) / implied_se(1.81, .042)
    visits = [('Day 56', 2.6, (3.6 - 1.5) / 3.92),
              ('Days 77/84 mean', 1.5, implied_se(1.5, .0049))]
    out = csv.writer(sys.stdout, lineterminator='\n')
    out.writerow(['visit', 'scenario', 'effect_loss', 'SE_multiplier', 'delta',
                  'benefit', 'SE', 'approx_p_two_sided', 'margin_above_5pct_cutoff'])
    for visit, effect, se in visits:
        def row(label, decrement, multiplier, shift=0):
            # 49/199 absent at each late visit, used only for the optional stress.
            b = effect - decrement - shift * 49 / 199
            s = se * multiplier
            p = 2 * normal.cdf(-abs(b / s))
            out.writerow([visit, label] + [f'{v:.7f}' for v in
                          (decrement, multiplier, shift, b, s, p, b-critical*s)])
        row('mADL11 normal approximation', 0, 1)
        row('effect only', loss, 1)
        row('SE only', 0, ratio)
        row('both Phase 2b changes', loss, ratio)
        row('proportional loss', effect * loss / 1.81, ratio)
        for decrement in (.35, .50):
            row('larger loss', decrement, ratio)
        if visit == 'Days 77/84 mean':
            for delta in (.25, .5, 1, 2.5, 5):
                row('both plus missingness proxy', loss, ratio, delta)


if __name__ == '__main__':
    main()
