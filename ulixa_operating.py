"""Reproduce the Ulixa ET operating bridge in USD millions. Run with Python 3."""
from pathlib import Path
from math import isclose


def sales_from_note():
    note = Path(__file__).with_name("Valuation.md").read_text(encoding="utf-8")
    line = next(s for s in note.splitlines() if s.startswith("2027–2050 USD millions in order"))
    sales = [float(v) for v in line.split(": ", 1)[1].split(". ", 1)[0].split(", ")]
    if len(sales) != 24:
        raise ValueError("Expected 24 values for 2027–2050")
    return sales


def bridge(sales, opening_nwc=0.0):
    """Approval case only. Supply direct product sales, excluding license income."""
    previous = opening_nwc
    for year, net in enumerate(sales, 2027):
        cogs = net * (0.05 if year == 2027 else 0.03)
        gross = net - cogs
        sm = max(200 if year < 2041 else 0, net * 0.15)
        rd = 25 if year < 2030 else 10
        outbound_royalty = 0.0
        da = net * 0.004
        ebit = gross - sm - rd - outbound_royalty - da
        tax = max(0.0, ebit) * 0.245
        capex = net * 0.006
        nwc = net * 0.07
        change = nwc - previous
        fcf = ebit - tax + da - capex - change
        yield (year, net, cogs, gross, sm, rd, da, ebit, tax, capex, nwc, change, fcf)
        previous = nwc


if __name__ == "__main__":
    rows = list(bridge(sales_from_note()))
    assert isclose(sum(row[-2] for row in rows), rows[-1][-3], abs_tol=1e-8)
    print("| Year | Sales | COGS | Gross profit | S&M | R&D | D&A | EBIT | Tax | Capex | NWC | ΔNWC | FCF |")
    print("|" + "---:|" * len(rows[0]))
    for year, *values in rows:
        print(f"| {year} | " + " | ".join(f"{v:,.2f}" for v in values) + " |")
