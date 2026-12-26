"""Generic substitution sensitivity. Run after ulixa_adoption.py."""
import csv
from pathlib import Path
root = Path(__file__).resolve().parent
# Approximate IQVIA slide 26, 2019–23 cohort, month 0 through 12.
uptake = [.19,.39,.47,.49,.53,.56,.58,.60,.62,.64,.66,.67,.69]
entry = 2041*12+6  # July, January = 0
def share(m, retained=.31, annual_loss=.20):
    if m < 0:
        return 1.
    if m <= 12:
        return 1-uptake[m]*(1-retained)/uptake[-1]
    return retained*(1-annual_loss)**((m-12)/12)
def average(y, *args):
    return sum(share(y*12+j-entry,*args) for j in range(12))/12
assert abs(share(12,.18)-.18)<1e-9
with (root/'Ulixa-adoption.csv').open() as f:
    data=list(csv.DictReader(f))
rows=[['year','molecule_paid_k','brand_share_IQVIA','brand_share_fast','brand_share_flat_tail','brand_paid_k_IQVIA','brand_paid_k_fast']]
for r in data:
    y=int(r['year'])
    volume=float(r['total_paid_k'])/float(r['brand_retained'])
    b,fast,flat=average(y),average(y,.18),average(y,.31,0)
    assert 0<=fast<=b<=flat<=1
    rows.append([y]+[round(x,8) for x in [volume,b,fast,flat,volume*b,volume*fast]])
with (root/'Ulixa-LOE-Excel.csv').open('w',newline='') as f:
    csv.writer(f,lineterminator='\n').writerows(zip(*rows))
for y,v,b,h,flat,q,z in rows[-10:]:
    print(y,round(b*100,2),round(h*100,2),round(v,2),round(q,2))
