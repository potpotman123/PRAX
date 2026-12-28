"""Independent recreation of the PRAX sum-of-the-parts in PRAX V4.xlsx (Valuation Summary tab).

Python 3, standard library. Run from this folder: python3 valuation_validation.py
Ulixa annual rows are exported from the workbook's Ulixa ET rNPV tab (ulixa_rows.json).
Relutrigine and elsunersen come from ../Other-Pipeline/rnpv_validation.py (copy alongside or adjust the path).
USD throughout; printed in USD millions.
"""
import json, os, sys
from datetime import date
here = os.path.dirname(os.path.abspath(__file__))
sys.path[:0] = [here, os.path.join(here, '..', 'Other-Pipeline')]
import rnpv_validation as OP

U = json.load(open(os.path.join(here, 'ulixa_rows.json')))
YEARS = list(range(2026, 2051)); N = 25
STUB = (date(2026, 12, 31) - date(2026, 12, 27)).days / 365
WACC = 0.0502 + 1.2 * 0.0462
TAX, FED, LIMIT, HAIRCUT = 0.245, 0.21, 0.80, 0.10
P_ULIXA, P_RELU = 0.40, OP.RELUTRIGINE['poa']
G_ULIXA, G_CORP = -0.16, -0.16
PRICE = 337.98

def path(first, growth_to=None, g=0.0, then=None):
    """first: list of values from 2027; grow by g through year growth_to; then: (factor_first, factor_after)."""
    out = [0.0] + list(first)
    while len(out) < N:
        y = 2026 + len(out)
        if growth_to and y > growth_to and then:
            out.append(out[-1] * (then[0] if y == growth_to + 1 else then[1]))
        else:
            out.append(out[-1] * (1 + g))
    return out

GA_A = path([110e6, 125e6, 135e6], 2040, 0.03, (0.75, 0.90))
GA_F = path([80e6, 55e6, 35e6], None, 0.02)
RD_A = path([60e6, 55e6, 50e6, 45e6], 2040, 0.025, (0.50, 0.90))
RD_F = path([55e6, 35e6, 20e6], None, 0.02)
WIND = [0.0, 60e6] + [0.0] * 23
OTHER = [0.0] * N
CAPEX = [0.0] + [2e6] * 24
DA = list(CAPEX)

NOL_2025, LOSS_2026E, CREDITS, CREDIT_YEAR = 657.2e6, 373.015e6, 40.2e6, 2031
CASH, STI, LTI, Q4_BURN, Q4_CAPEX = 361.851e6, 383.472e6, 540.703e6, 90.0e6, 0.5e6
BASIC, PFW, OPTIONS, STRIKE, RSU, PSU = 27_951_553, 1_243_933, 1_873_889, 103.06, 532_521, 131_802

def df(w, t): return (1 + w) ** -(STUB + t)

def pv(row, w, g, start=1):
    return sum(row[t] * df(w, t) for t in range(start, N)) + row[-1] * (1 + g) / (w - g) * df(w, N - 1)

def pipeline(asset, w):
    OP.WACC = w
    r = OP.run(asset)
    OP.WACC = 0.0502 + 1.2 * 0.0462
    return r

def nol_value(taxable, w, credits):
    bal, total, ok = NOL_2025 + LOSS_2026E, 0.0, True
    for t in range(1, N):
        ti = taxable[t]
        used = min(bal, LIMIT * max(0.0, ti))
        bal = bal + max(0.0, -ti) - used
        ok &= bal >= -1e-6
        total += (FED * used + (credits if YEARS[t] == CREDIT_YEAR else 0.0)) * df(w, t)
    return total, ok

def ulixa_ufcf(m):
    out = []
    for t in range(N):
        ebit = m * (U['gp'][t] - U['sm'][t]) - U['rd'][t]
        out.append(ebit * (1 - U['tax'][t] * (ebit > 0)) - m * U['capex'][t] - m * U['nwc'][t])
    return out

def sotp(p=P_ULIXA, w=WACC, m=1.0, cash_adj=0.0, corp_mult=1.0, shares=None, taxable=True):
    relu, elsu = pipeline(OP.RELUTRIGINE, w), pipeline(OP.ELSUNERSEN, w)
    r_ebit = [x['ebit'] for x in relu['rows']]
    uf = ulixa_ufcf(m)
    X = pv(uf, w, G_ULIXA)
    u2026 = U['ufcf'][0] * df(w, 0)
    costA = [corp_mult * (GA_A[t] + RD_A[t] + OTHER[t]) for t in range(N)]
    costF = [corp_mult * (GA_F[t] + RD_F[t] + WIND[t] + OTHER[t]) for t in range(N)]
    shA = [TAX * min(costA[t], max(0.0, U['ebit'][t])) * taxable for t in range(N)]
    shF = [P_RELU * TAX * min(costF[t], max(0.0, r_ebit[t])) * taxable for t in range(N)]
    ufA = [-costA[t] + shA[t] + DA[t] - CAPEX[t] for t in range(N)]
    ufF = [-costF[t] + shF[t] + DA[t] - CAPEX[t] for t in range(N)]
    cA, cF = pv(ufA, w, G_CORP), pv(ufF, w, G_CORP)
    corp = cF + p * (cA - cF)
    vA, okA = nol_value([U['ebit'][t] - costA[t] for t in range(N)], w, CREDITS)
    vF, okF = nol_value([r_ebit[t] - costF[t] for t in range(N)], w, 0.0)
    tax_asset = (1 - HAIRCUT) * (p * vA + (1 - p) * P_RELU * vF) * taxable
    cash = CASH + STI + LTI - Q4_BURN - Q4_CAPEX + cash_adj
    fdso = shares or (BASIC + PFW + OPTIONS * max(0, 1 - STRIKE / PRICE) + RSU + PSU)
    ulixa_rnpv = u2026 + p * X
    gross = ulixa_rnpv + relu['rnpv'] + elsu['rnpv']
    ev = gross + corp - u2026
    equity = ev + cash + tax_asset
    fixed = relu['rnpv'] + elsu['rnpv'] + cF + cash + (1 - HAIRCUT) * P_RELU * vF * taxable
    slope = X + (cA - cF) + (1 - HAIRCUT) * (vA - P_RELU * vF) * taxable
    return dict(X=X, ulixa=ulixa_rnpv, relu=relu['rnpv'], elsu=elsu['rnpv'], gross=gross, corp=corp, cA=cA, cF=cF,
                adj=-u2026, ev=ev, cash=cash, tax=tax_asset, vA=vA, vF=vF, equity=equity, fdso=fdso,
                price=equity / fdso, fixed=fixed, slope=slope, nol_ok=okA and okF,
                exp_ufcf=[ufF[t] + p * (ufA[t] - ufF[t]) for t in range(N)], relu_rows=relu['rows'], elsu_rows=elsu['rows'])

if __name__ == '__main__':
    b = sotp(); mm = lambda v: f'{v/1e6:>10,.1f}'
    print('Base case, USD millions and $/share')
    for k, lab in [('ulixa', 'Ulixa rNPV'), ('relu', 'Relutrigine rNPV'), ('elsu', 'Elsunersen rNPV'), ('gross', 'Gross pipeline'),
                   ('corp', 'Corporate overhead NPV'), ('adj', 'Other operating adjustments'), ('ev', 'Enterprise value'),
                   ('cash', 'Net financial assets'), ('tax', 'Incremental tax assets'), ('equity', 'Intrinsic equity value')]:
        print(f'  {lab:<30}{mm(b[k])}{b[k]/b["fdso"]:>10,.2f}')
    print(f'  FDSO {b["fdso"]:,.0f} | implied ${b["price"]:,.2f} vs ${PRICE} | {b["price"]/PRICE-1:+.1%}')
    mkt = PRICE * b['fdso']
    print(f'  market-implied Ulixa PoS (corporate and tax vary with approval): {(mkt - b["fixed"]) / b["slope"]:.1%}')
    simple = mkt - b['cash'] - b['tax'] - b['corp'] - b['relu'] - b['elsu'] - b['adj']
    print(f'  market-implied Ulixa rNPV (base overhead and tax): {mm(simple)} | simple implied PoS {simple / b["X"]:.1%}')
    f = sotp(p=0.0)
    print(f'  Ulixa failure case: equity {mm(f["equity"])} | ${f["price"]:,.2f}/share | {f["price"]/PRICE-1:+.1%}')
    print(f'  NOL limits respected: {b["nol_ok"]} | approval-case corp PV {mm(b["cA"])} | failure-case {mm(b["cF"])} | vA {mm(b["vA"])} vF {mm(b["vF"])}')
    cum = 0; low = 0
    for t in range(1, 8):
        cum += b['exp_ufcf'][t] + U['ufcf'][t] * P_ULIXA + b['relu_rows'][t]['risk'] + b['elsu_rows'][t]['risk']; low = min(low, cum)
    print(f'  expected cumulative cash need 2027-33 trough: {mm(low)} vs liquidity {mm(b["cash"])}')
    print('\nSensitivity 1: implied price, Ulixa PoS (rows) x WACC (cols)')
    ws = [WACC - .02, WACC - .01, WACC, WACC + .01, WACC + .02]
    print('        ' + ''.join(f'{w:>9.2%}' for w in ws))
    for p in (0, .2, .4, .6, .8, 1):
        print(f'  {p:>4.0%}  ' + ''.join(f'{sotp(p=p, w=w)["price"]:>9.2f}' for w in ws))
    print('\nSensitivity 2: implied price, Ulixa PoS (rows) x Ulixa net revenue multiplier (cols)')
    ms = [.5, .75, 1, 1.25, 1.5]
    print('        ' + ''.join(f'{m:>9.0%}' for m in ms))
    for p in (0, .2, .4, .6, .8, 1):
        print(f'  {p:>4.0%}  ' + ''.join(f'{sotp(p=p, m=m)["price"]:>9.2f}' for m in ms))
    print('\nStress tests (implied price)')
    for lab, kw in [('corporate costs +25%', dict(corp_mult=1.25)), ('corporate costs -25%', dict(corp_mult=.75)),
                    ('cash -$200mm', dict(cash_adj=-200e6)), ('FDSO +10%', dict(shares=b['fdso'] * 1.1)),
                    ('no taxable income (no shields, no NOL value)', dict(taxable=False))]:
        print(f'  {lab:<46}{sotp(**kw)["price"]:>9.2f}')
