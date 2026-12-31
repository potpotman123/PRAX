"""Independent check of the 'Other Pipeline rNPV' worksheet (relutrigine, elsunersen).

Python 3, standard library only, no file writes unless --csv is passed.
Mirrors the worksheet logic line by line so the Excel outputs can be reconciled.
All dollar amounts are USD; the printout converts to USD millions.
Central case as of the 27 Dec 2026 valuation date. See Assumption-Summary.md for sources.
"""
import sys
from datetime import date

YEARS = list(range(2026, 2051))
WACC = 0.0502 + 1.2 * 0.0462            # workbook cost of equity, 10.56%
STUB = (date(2026, 12, 31) - date(2026, 12, 27)).days / 365
TAX, CAPEX, NWC, DA = 0.245, 0.006, 0.07, 0.0
SHARES = 29_192_176                     # common + pre-funded warrants (Cover!F10)


def series(spec, default=0.0):
    """spec: {first_year: value} step function carried forward."""
    out, cur = [], default
    for y in YEARS:
        if y in spec:
            cur = spec[y]
        out.append(cur)
    return out


RELUTRIGINE = dict(
    name="Relutrigine",
    pop0=200_000, growth=0.005, dx=0.50, elig=0.30, peak_pen=0.15,
    ramp=series({2028: .05, 2029: .20, 2030: .40, 2031: .60, 2032: .80, 2033: .95, 2034: 1.0}),
    wac0=250_000, price_inc=0.02, gtn=0.25,
    brand=series({2026: 1.0, 2041: .50, 2042: .25, 2043: .15, 2044: .10}),
    exus=series({2029: .10, 2030: .20, 2031: .30}),
    cogs=series({2026: .05, 2030: .04, 2031: .03}),
    royalty=0.0, profit_share=0.0,
    rd=series({2027: 60e6, 2028: 30e6, 2029: 15e6, 2041: 5e6}),
    sm=[0, 20e6, 120e6] + [150e6 * 1.03 ** i for i in range(12)] + [40e6, 20e6, 10e6] + [10e6] * 7,
    milestones=series({}),
    poa=0.45, tg=-0.16,
)

ELSUNERSEN = dict(
    name="Elsunersen",
    pop0=1_000, growth=0.01, dx=0.60, elig=0.80, peak_pen=0.50,
    ramp=series({2028: .10, 2029: .35, 2030: .60, 2031: .80, 2032: .95, 2033: 1.0}),
    wac0=500_000, price_inc=0.02, gtn=0.20,
    brand=series({2026: 1.0, 2043: .85, 2044: .75, 2045: .65, 2046: .55, 2047: .50}),
    exus=series({2029: .15, 2030: .30, 2031: .40}),
    cogs=series({2026: .08}),
    royalty=0.22, profit_share=0.12,
    rd=series({2027: 50e6, 2028: 25e6, 2029: 15e6, 2043: 8e6}),
    sm=[0, 5e6, 20e6] + [25e6 * 1.03 ** i for i in range(22)],
    milestones=series({2028: 18e6, 2029: 0.0}),
    poa=0.55, tg=-0.10,
)
assert len(RELUTRIGINE["sm"]) == 25 and len(ELSUNERSEN["sm"]) == 25


def run(a, poa=None, wac0=None, delay=0, peak_pen=None):
    poa = a["poa"] if poa is None else poa
    wac0 = a["wac0"] if wac0 is None else wac0
    peak = a["peak_pen"] if peak_pen is None else peak_pen
    n = len(YEARS)
    shift = lambda v: ([v[0]] * delay + list(v))[:n] if delay else list(v)
    ramp, exus = shift(a["ramp"]), shift(a["exus"])
    rd, sm, ms = shift(a["rd"]), shift(a["sm"]), shift(a["milestones"])
    rows, pop, wac, prev_ww, cum = [], a["pop0"], wac0, 0.0, 0.0
    for t, y in enumerate(YEARS):
        if t:
            pop *= 1 + a["growth"]
            wac *= 1 + a["price_inc"] * (ramp[t] > 0) * (ramp[t - 1] > 0)
        eligible = pop * a["dx"] * a["elig"]
        treated = eligible * peak * ramp[t]
        net = wac * (1 - a["gtn"])
        us = treated * net * a["brand"][t]
        ww = us * (1 + exus[t])
        gp = ww * (1 - a["cogs"][t] - a["royalty"])
        pre = gp - rd[t] - sm[t] - ms[t]
        share = max(0.0, pre) * a["profit_share"]
        ebit = pre - share
        nopat = ebit - max(0.0, ebit) * TAX
        ufcf = nopat + DA * ww - CAPEX * ww - (NWC * (ww - prev_ww) if t else 0.0)
        cum += ww
        pos = 1.0 if cum == 0 else poa
        df = (1 + WACC) ** -(STUB + t)
        rows.append(dict(year=y, eligible=eligible, treated=treated, net=net, us=us, ww=ww, ebit=ebit,
                         ufcf=ufcf, risk=ufcf * pos, df=df))
        prev_ww = ww
    last, k = rows[-1], (1 + a["tg"]) / (WACC - a["tg"])
    rnpv = sum(r["risk"] * r["df"] for r in rows) + last["risk"] * k * last["df"]
    npv = sum(r["ufcf"] * r["df"] for r in rows) + last["ufcf"] * k * last["df"]
    peak_row = max(rows, key=lambda r: r["ww"])
    launch = next(r for r in rows if r["ww"] > 0)
    return dict(rows=rows, rnpv=rnpv, npv=npv, peak=peak_row, launch=launch,
                tv_share=last["risk"] * k * last["df"] / rnpv)


def report(a):
    r = run(a)
    p, l = r["peak"], r["launch"]
    print(f"\n{a['name']}")
    print(f"  launch {l['year']}, eligible US patients at launch {l['eligible']:,.0f}")
    print(f"  peak WW net sales ${p['ww']/1e6:,.1f}mm in {p['year']} ({p['treated']:,.0f} US treated, "
          f"net ${p['net']:,.0f}/yr, EBIT margin {p['ebit']/p['ww']:.1%})")
    print(f"  unrisked NPV ${r['npv']/1e6:,.2f}mm | rNPV at {a['poa']:.0%} ${r['rnpv']/1e6:,.2f}mm "
          f"| ${r['rnpv']/SHARES:,.2f}/share | terminal value {r['tv_share']:.1%} of rNPV")
    return r


def sensitivities(a):
    print(f"  sensitivities, rNPV $mm ({a['name']})")
    for label, kw in [("PoA -15pp", dict(poa=a["poa"] - .15)), ("PoA +15pp", dict(poa=a["poa"] + .15)),
                      ("launch +1 yr", dict(delay=1)), ("launch +2 yr", dict(delay=2)),
                      ("WAC -40%", dict(wac0=a["wac0"] * .6)), ("WAC +60%", dict(wac0=a["wac0"] * 1.6)),
                      ("peak penetration x0.5", dict(peak_pen=a["peak_pen"] * .5)),
                      ("peak penetration x2", dict(peak_pen=a["peak_pen"] * 2))]:
        print(f"    {label:<24}{run(a, **kw)['rnpv']/1e6:>10,.1f}")


if __name__ == "__main__":
    total = 0.0
    out = {}
    for asset in (RELUTRIGINE, ELSUNERSEN):
        out[asset["name"]] = report(asset)
        sensitivities(asset)
        total += out[asset["name"]]["rnpv"]
    print(f"\nCombined rNPV ${total/1e6:,.2f}mm | ${total/SHARES:,.2f}/share")
    if "--csv" in sys.argv:
        with open("Annual-Forecast.csv", "w") as f:
            f.write("asset,year,us_eligible_patients,us_treated_patients,net_price_usd,us_net_sales_musd,"
                    "ww_net_sales_musd,ebit_musd,ufcf_musd,risk_adj_ufcf_musd,discount_factor\n")
            for name, r in out.items():
                for x in r["rows"]:
                    f.write(f"{name},{x['year']},{x['eligible']:.0f},{x['treated']:.1f},{x['net']:.0f},"
                            f"{x['us']/1e6:.2f},{x['ww']/1e6:.2f},{x['ebit']/1e6:.2f},{x['ufcf']/1e6:.2f},"
                            f"{x['risk']/1e6:.2f},{x['df']:.5f}\n")
