# Corporate operating build | History, residual costs, tax assets, liquidity and share count

28 December 2026 · Valuation date 27 December 2026 · USD millions · Excel tab `Corporate Operating Build` in `PRAX V4.xlsx` · [Historical data](Historical-Financials.csv) · [Reproduce](../SOTP/valuation_validation.py)

**Purpose.** Value what the asset tabs leave out: corporate overhead, shared R&D staff, tax assets, cash and dilution. The result is a corporate overhead NPV of −$899M, an incremental tax asset of $112M, $1,196M of year-end liquidity and 31.16M fully diluted shares.

## Historical financials

Sources: [FY2025 Form 10-K](https://www.sec.gov/Archives/edgar/data/1689548/000168954826000029/prax-20251231.htm) (statements of operations, cash flows, segment and tax notes) and [Form 10-Q for 30 September 2026](https://www.sec.gov/Archives/edgar/data/0001689548/000168954826000089/prax-20260930.htm). Q4 2026 is an estimate held near the Q3 run-rate.

| | 2023A | 2024A | 2025A | 9M 2026A | 2026E |
|---|---:|---:|---:|---:|---:|
| Collaboration revenue | 2.4 | 8.6 | 0 | 0 | 0 |
| R&D | 86.8 | 152.4 | 267.1 | 211.6 | 276.6 |
| G&A | 42.1 | 56.3 | 59.1 | 98.1 | 148.1 |
| Other income, net | 3.1 | 17.3 | 22.9 | 39.2 | 51.7 |
| Net loss | (123.3) | (182.8) | (303.3) | (270.5) | (373.0) |
| Cash used in operations | (111.1) | (131.8) | (249.1) | (245.4) | (335.4) |
| Stock-based compensation | 24.9 | 41.4 | 33.9 | 43.3 | 58.3 |
| Capital expenditures | 0.1 | 0 | 0.1 | 1.9 | 2.4 |
| Net financing proceeds | 91.9 | 514.3 | 702.2 | 614.9 | 614.9 |
| Cash and securities, period end | 81.4 | 469.6 | 926.1 | 1,286.0 | 1,195.5 |

Net loss exceeds cash burn mainly because of stock-based compensation. Interest income offset $39M of the nine-month 2026 burn. 2023 year-end liquidity is derived from the reported $388.2M increase during 2024.

## R&D by program and what is already in the asset tabs

| | 2023A | 2024A | 2025A | 9M 2026A |
|---|---:|---:|---:|---:|
| Ulixacaltamide | 19.5 | 69.2 | 63.2 | 46.7 |
| Relutrigine | 4.0 | 6.3 | 46.0 | 43.6 |
| Elsunersen | 14.6 | 2.1 | 6.8 | 13.9 |
| Vormatrigine | 6.3 | 18.4 | 74.1 | 44.0 |
| Other early-stage | 7.1 | 4.6 | 8.0 | 15.4 |
| Personnel-related | 29.1 | 43.4 | 58.7 | 50.6 |
| Other unallocated (residual) | 6.3 | 8.4 | 10.4 | (2.6) |
| Reported R&D | 86.8 | 152.4 | 267.1 | 211.6 |

Program lines come from the segment note; personnel from MD&A. The residual is negative in 2026 because the segment program lines include some non-R&D items. Reported data; the residual is calculated.

**Allocation.** Direct trial, manufacturing, royalty, post-marketing and selling costs for Ulixa, relutrigine and elsunersen sit in their asset tabs. Vormatrigine and earlier programs are excluded on both sides: no value is credited and no spend is deducted (decision of 28 December). The corporate build therefore carries only shared staff: regulatory, medical, safety, CMC and platform people. 2026E personnel and indirect R&D is about $85M; roughly 36% follows the excluded programs by share of external spend, leaving about $55–60M.

**Asymmetry and omitted option value.** Excluding vormatrigine removes about $55M a year of trial spend and whatever the program is worth. POWER1 [missed its primary endpoint in June 2026](https://www.barchart.com/story/news/2243176/praxis-precision-medicines-provides-vormatrigine-program-update) and POWER2 was restarted with a new design. Management guides to $4B peak. This is the largest open item in the SOTP.

## G&A normalization

| | $M |
|---|---:|
| Q3 2026 reported G&A | 42.7 |
| Annualized | 170.8 |
| Less identifiable commercial readiness | (79.0) |
| Normalized corporate G&A baseline | 91.8 |

Q3 2026 G&A rose $30.1M year on year: professional fees +$9.4M (commercial spend ahead of launches), personnel +$17.2M (headcount and stock compensation), other +$3.5M. Commercial readiness is estimated as all of the professional-fee increase, about three quarters of the non-stock-compensation personnel increase and half of other, annualized. Analyst estimate; the filing does not split it. FY2025 G&A before the launch build was $59.1M. Launch selling costs are already in the Ulixa tab (100% of first-year sales, then 40% falling to 15%), so they are removed here.

## Corporate cost forecast

Two cases, weighted by the Ulixa approval probability in the workbook (40%). Costs are not multiplied by that probability a second time.

| $M | 2027 | 2028 | 2029 | 2030 | 2035 | 2040 | 2045 |
|---|---:|---:|---:|---:|---:|---:|---:|
| Approval case G&A | 110 | 125 | 135 | 139 | 161 | 187 | 92 |
| Approval case unallocated R&D | 60 | 55 | 50 | 45 | 51 | 58 | 19 |
| Failure case G&A | 80 | 55 | 35 | 36 | 39 | 44 | 48 |
| Failure case unallocated R&D | 55 | 35 | 20 | 20 | 23 | 25 | 27 |
| Failure case wind-down | 60 | | | | | | |

- **Approval case.** A commercial neurology company's finance, legal, HR, IT, executive and public-company costs, growing 3% a year to 2040 and cut after loss of exclusivity. For scale, Harmony Biosciences and Acadia carry roughly $100M or more of non-selling G&A at well under $1B of sales (recalled, not re-verified). Comparable-derived with judgment.
- **Failure case.** A restructured rare-epilepsy company. From 2029 the figures are weighted about 75% for at least one of relutrigine or elsunersen reaching market. Analyst judgment.
- **Wind-down.** $60M in 2027 for severance, contract exits and inventory if Ulixa is not approved. Analyst judgment.
- **Stock-based compensation** is inside these figures as a real cost and is not added back. Existing awards are counted once, in the diluted share count. Unrecognized cost at 30 September 2026 was $63.0M (RSUs), $37.3M (options) and $4.4M (PSUs).
- **Capex and D&A** $2M a year each. **Working capital** zero.
- **Tax shield.** Overhead is deductible only where product profit exists: 24.5% of cost up to Ulixa EBIT in the approval case; in the failure case up to relutrigine EBIT, weighted by its 45% approval probability.
- **After 2050.** Expected cost declines 16% a year, matching the Ulixa tail. PV −$18M.

Result: approval-case NPV −$1,256M, failure-case −$661M, expected **−$899M**.

## Tax assets

[FY2025 10-K, income taxes](https://www.sec.gov/Archives/edgar/data/1689548/000168954826000029/prax-20251231.htm): federal NOLs $657.2M ($649.5M indefinite), state NOLs $515.6M, federal R&D and orphan credits $40.2M, full valuation allowance, no Section 382 study. Adding the 2026E loss gives about $1,030M of federal NOLs at year-end.

The asset tabs tax positive EBIT at 24.5%, so NOL savings are incremental. Two schedules apply the 80% annual limit and a 21% federal rate:

- Ulixa approved: taxable income is Ulixa EBIT less approval-case overhead. PV of savings $190M, including credits used in 2031.
- Ulixa not approved, relutrigine approved: PV $180M.
- Expected value = 40% × 190 + 60% × 45% × 180 = $125M, less a 10% haircut for ownership-change limits and timing = **$112M**.

State NOLs and state credits are not valued. Where no product reaches profit the NOLs are worth nothing.

## Liquidity, claims and share count

| Liquidity bridge | $M |
|---|---:|
| Cash and equivalents, 30 Sept 2026 | 361.9 |
| Short-term marketable securities | 383.5 |
| Long-term marketable securities | 540.7 |
| Reported gross liquidity | 1,286.0 |
| Estimated Q4 operating burn, net of interest | (90.0) |
| Capital expenditures | (0.5) |
| **Estimated liquidity at year-end 2026** | **1,195.5** |

The bridge runs to 31 December, so the forward build starts in 2027 and the four days after the valuation date are counted once. No offering or at-the-market sale was identified after 30 September. No debt, converts or royalty financing. The $0.7M operating lease is an operating cost and is not deducted (the Cover tab shows it as debt). Milestones and royalties owed on elsunersen are in its asset tab.

| Fully diluted shares | Shares |
|---|---:|
| Common, 4 Nov 2026 (10-Q cover) | 27,951,553 |
| Pre-funded warrants ($0.0001 strike) | 1,243,933 |
| Options, 1,873,889 at $103.06, treasury method at $337.98 | 1,302,485 |
| Unvested RSUs | 532,521 |
| Unvested PSUs | 131,802 |
| **Fully diluted** | **31,162,294** |

Only one average option strike is disclosed, so tranches could not be used. At the model's own value per share the treasury method would add fewer shares; the effect is under 2%.

**Financing.** Expected cumulative cash need across all assets and overhead troughs near $0.5B by the early 2030s against $1.2B of liquidity, so no new equity is assumed. A Ulixa failure would not change that.

## Discrepancies between the workbook and earlier notes

- The Cover and asset tabs divide by 29,192,176 shares (common plus pre-funded warrants). The summary uses 31.16M fully diluted, so per-share figures differ by about 6%.
- The Ulixa tab includes $25M of 2026 R&D in its rNPV. The summary adds it back because the liquidity bridge already runs to year-end.
- The Ulixa RPM uses 15% / 5% mature capture and a $65,000 launch WAC. [Ulixa-current.md](../Ulixa-current.md) uses 30% / 8% and $75,000. The workbook governs.
- The $2.5B other-asset placeholder and the 45% flat cash margin in [Valuation.md](../Valuation.md) are superseded.
