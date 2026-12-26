"""Run python3 ulixa_adoption.py to rebuild both US curves. Standard library only."""
import csv
from math import exp
from pathlib import Path

ROOT = Path(__file__).resolve().parent
# Segment name, diagnosed weight, annual decision intensity, mature Rx share
segments = [('inadequate', .26, .35, .30), ('controlled', .39, 0., 0.),
            ('untreated', .35, .10, .08)]
ramp = [.25, .60, .80, .90, .95] + [1.] * 19
brand = [1.] * 14 + [.75, .20, .10, .075, .05, .04, .03, .025, .02, .015]
conversion, months = .70, 15
assert abs(sum(x[1] for x in segments)-1)<1e-9
assert abs(sum(w*p for w,p in zip([.5,.3,.1,.1],[.15,.40,.50,.60]))-.305)<1e-9
years = list(range(2027,2051))
names = [x[0] for x in segments]
rows = [['year','adoption_factor','brand_retained']+[n+'_rx_share' for n in names]+
        [n+'_paid_penetration' for n in names]+[n+'_paid_k' for n in names]+['total_paid_k','written_starts_k','conversion','paid_starts_k','opening_k','stops_k','closing_k','mean_molecule_k']]
opening = [0.]*3
for i, year in enumerate(years):
    t = year-2026
    diagnosed = 342471*1.008**t*.026*(.20+.0025*t)
    rx, penetration, paid = [], [], []
    start = sum(opening)
    written = avg = 0.
    for j, (_, weight, decision, capture) in enumerate(segments):
        pool = diagnosed*weight
        share = capture*ramp[i]
        a = decision*share*conversion
        # dA/dt = a*(pool-A) - (12/months)*A. Pool constant within year.
        k = a+12/months
        equilibrium = pool*a/k
        gap = opening[j]-equilibrium
        mean = equilibrium+gap*(1-exp(-k))/k
        opening[j] = equilibrium+gap*exp(-k)
        assert 0 <= mean <= pool and 0 <= opening[j] <= pool
        written += (pool-mean)*decision*share
        avg += mean
        rx.append(share)
        penetration.append(mean/pool*brand[i])
        paid.append(mean*brand[i])
    stops = avg*12/months
    assert abs(start + written*conversion - stops - sum(opening)) < 1e-8
    rows.append([year,ramp[i],brand[i]]+[round(x,10) for x in rx+penetration+paid+[sum(paid),written,conversion,written*conversion,start,stops,sum(opening),avg]])
assert len(rows)==25 and max(rows[1:],key=lambda x:x[12])[0]==2040
for filename, data in [('Ulixa-adoption.csv', rows), ('Ulixa-Excel-rows.csv',zip(*rows))]:
    with (ROOT/filename).open('w',newline='') as f:
        csv.writer(f,lineterminator='\n').writerows(data)
for row in rows[1:]:
    print(row[0], *(f'{x*100:.4f}' for x in row[6:9]),f'{row[12]:.2f}')
