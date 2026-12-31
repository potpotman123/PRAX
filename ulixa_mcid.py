"""Audit the Essential3 Study 1 mADL11 chart. Python 3.8+, standard library.
Render the inferred counts and missing-score scenarios with python3 ulixa_mcid.py.
Use --fit for the denominator diagnostic. See Ulixa-MCID.md for sources.
"""
import csv
from math import sqrt
from statistics import NormalDist
import sys

# Farmer AAN 2026 slide 12, rendered at 2048 x 1152. Study 1 only.
# Triples are y pixels (bar, upper cap, lower cap) for 1x, 2x, 3x 1.25.
# Other inputs: randomized n, observed n (Study 1 disposition and slide 14).
CHART = {
    (56, "Ulixa"): (236, 160, [(475.65,422.02,533.44),(587.87,530.18,644.55),(667.44,609.88,720.16)]),
    (56, "Placebo"): (237, 229, [(641.30,592.99,687.12),(726.24,680.21,767.05),(795.03,753.05,829.19)]),
    (84, "Ulixa"): (236, 150, [(509.46,452.48,569.50),(589.40,529.83,647.81),(669.35,609.85,723.50)]),
    (84, "Placebo"): (237, 221, [(657.43,608.65,703.45),(718.52,671.30,760.60),(800.05,757.59,834.10)]),
}
Z = NormalDist().inv_cdf(.975)
Y0, Y80 = 938.5, 340.5
SCALE = (Y0 - Y80) / .80


def wilson(k, n):
    p = k/n
    a = Z**2/n
    mid = (p + a/2) / (1+a)
    half = sqrt(a*(p*(1-p) + a/4))/(1+a)
    return mid-half, mid+half


def fit(n, bars):
    counts, residuals = [], []
    for bar in bars:
        k = round(n * (Y0 - bar[0]) / SCALE)
        counts.append(k)
        lo, hi = wilson(k, n)
        residuals.extend(Y0 - SCALE*p - y for p, y in zip((k/n, hi, lo), bar))
    return (sqrt(sum(d*d for d in residuals)/len(residuals)),
            max(map(abs, residuals)), n, counts)


def gap_ci(x, n, y, m):
    # Newcombe score interval for the difference of two independent proportions.
    a, b = x/n, y/m
    al, ah = wilson(x, n)
    bl, bh = wilson(y, m)
    return a-b-sqrt((a-al)**2 + (bh-b)**2), a-b+sqrt((ah-a)**2 + (b-bl)**2)


def main():
    counts = {}
    for key, (rand, obs, bars) in CHART.items():
        ranked = sorted(fit(n, bars) for n in range(1,rand+1))
        rms, worst, n, counts[key] = ranked[0]
        assert n == obs and worst < 1
        if '--fit' in sys.argv:
            print(*key, 'best n', n, 'counts', counts[key],
                  'RMS px %.3f, max px %.3f, randomized n RMS px %.3f' %
                  (rms, worst, fit(rand, bars)[0]))
    if '--fit' in sys.argv:
        return
    out = csv.writer(sys.stdout, lineterminator='\n')
    out.writerow(('day','improvement_at_least','inferred_U','obs_U','rand_U',
                  'inferred_P','obs_P','rand_P','chart_U_pct','chart_P_pct',
                  'chart_gap_pp','missing_fail_U_pct','missing_fail_P_pct',
                  'missing_fail_gap_pp','conditional_95_lo_pp','conditional_95_hi_pp',
                  'both_missing_at_observed_placebo_rate_gap_pp'))
    for day in (56,84):
        u, p = (day,'Ulixa'), (day,'Placebo')
        n, a, _ = CHART[u]
        m, b, _ = CHART[p]
        for i, (x,y) in enumerate(zip(counts[u],counts[p]), 1):
            alternate = (x + (n-a)*y/b)/n - y/b
            rates = (x/a, y/b, x/a-y/b, x/n, y/m, x/n-y/m, *gap_ci(x,n,y,m), alternate)
            out.writerow([day, 1.25*i, x,a,n,y,b,m] + [f'{v*100:.3f}' for v in rates])


if __name__ == '__main__':
    main()
