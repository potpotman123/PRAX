"""Recreate the 27 Dec 2026 user case. Python 3, standard library, no file writes."""
from pathlib import Path
from math import isclose
from datetime import date

# Rounded worldwide sales supplied by the user, kept separate from US reconstruction.
note = Path(__file__).with_name("Valuation.md").read_text()
sales = list(map(float, note.split("2027–2050 USD millions in order: ")[1].split(". ")[0].split(", ")))
assert len(sales) == 24
pos, wacc, g = .40, .1056, -.16
stub = (date(2026,12,31) - date(2026,12,27)).days / 365
# Earlier provisional denominator only, never a verified FDSO.
shares = 29.192176

def survival(t):
    if t <= .25:
        return .65**(4*t)
    if t <= 1:
        return .65*(.35/.65)**((t-.25)/.75)
    if t <= 2:
        return .35*.60**(t-1)
    return .35*.60*.80**(t-2)

steps = 1200
ages = [(i+.5)/steps for i in range(4*steps)]
weights = [sum(survival(t)*max(0,1-abs(t-j)) for t in ages)/steps for j in range(4)]
while len(weights)<24:
    weights.append(weights[-1]*.80)

def model():
    starts = []
    last = 0
    for i,ww in enumerate(sales):
        year = 2027+i
        dx = 342471000*1.008**(i+1)*.026*(.2025+.0025*i)
        ramp = [.25,.60,.80,.90,.95,1][min(i,5)]
        written = dx*(.65*.40*.35*.30 + .35*.10*.08)*ramp
        starts.append(.70*written)
        paid = sum(a*b for a,b in zip(reversed(starts),weights))
        price = 75000*1.025**i*.65
        # Diagnostic only. After 2040 this residual also contains generic erosion.
        ratio = ww*1e6/(price*paid)
        cogs = ww*[.05,.04,.03,.02][min(i,3)]
        sm = ww*[1,.40,.30,.25,.22,.20,.18,.16,.15][min(i,8)]
        # Inferred annual escalator, continued beyond visible period as a proxy.
        rd = 25 if i<2 else 10*1.025**(i-2)
        da = .004*ww
        ebit = ww-cogs-sm-rd-da
        nopat = ebit-.245*max(0,ebit)
        change = .07*(ww-last)
        last = ww
        fcf = nopat+da-.006*ww-change
        df = (1+wacc)**-(stub+i+1)
        yield (year,dx,written,starts[-1],paid,price,ratio,ww,cogs,sm,rd,da,ebit,nopat,change,fcf,pos*fcf,df,pos*fcf*df)

if __name__ == "__main__":
    rows = list(model())
    assert round(rows[0][3]) == 9574 and round(rows[0][4]) == 3158
    assert abs(rows[13][4]-78130)<2
    assert isclose(sum(r[14] for r in rows),.07*sales[-1])
    print("Year Dx Written PaidStarts MoleculeYears NetUSD WW_over_US_before_LOE WWsales COGS SM RD DA EBIT NOPAT dNWC FCF rFCF DF PV")
    for y,*values in rows:
        print(y, *(round(v,5) for v in values))
    pv = sum(r[-1] for r in rows)
    tv = rows[-1][16]*(1+g)/(wacc-g)
    tail = tv*rows[-1][17]
    for k,v in [('Explicit PV',pv),('2050 TV',tv),('Tail PV',tail),('rNPV',pv+tail),('Per provisional share',(pv+tail)/shares)]:
        print(k,round(v,2))
