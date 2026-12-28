# PRAX sum-of-the-parts | Valuation summary, market-implied expectations and Ulixa failure case

28 December 2026 · Valuation date 27 December 2026 · Excel tab `Valuation Summary` in `PRAX V4.xlsx` · [Reproduce](valuation_validation.py) · [Sensitivities](Sensitivity-Analysis.csv) · [Corporate build](../Corporate/Corporate-Build.md) · [Relutrigine and elsunersen](../Other-Pipeline/Assumption-Summary.md)

| Final valuation | $M | $/share |
|---|---:|---:|
| Ulixa rNPV (40%) | 2,123.9 | 68.16 |
| Relutrigine rNPV (45%) | 1,385.7 | 44.47 |
| Elsunersen rNPV (55%) | 57.4 | 1.84 |
| Other pipeline (not valued) | 0 | 0 |
| Gross pipeline value | 3,567.0 | 114.47 |
| Corporate overhead NPV | (899.2) | (28.86) |
| Other adjustments | 25.0 | 0.80 |
| Enterprise value | 2,692.8 | 86.41 |
| Net financial assets | 1,195.5 | 38.36 |
| Incremental tax assets | 112.3 | 3.60 |
| **Intrinsic equity value** | **4,000.6** | **128.38** |
| Current share price (23 Dec 2026) | | 337.98 |
| Upside / (downside) | | (62.0%) |

Per share on 31.16M fully diluted shares. Every figure is conditional on the inputs currently in the workbook.

**The result depends on which Ulixa case is in the workbook.** The RPM tab currently carries 15% / 5% mature capture and a $65,000 launch WAC, which gives Ulixa $2.1B risk-adjusted. The repo's own current case ([Ulixa-current.md](../Ulixa-current.md): 30% / 8%, $75,000) gives about $5.6B, which would put the SOTP near $240 a share before second-order tax effects. That figure is an approximation and was not run through the workbook.

## Method

- Asset rNPVs come straight from their tabs. Unrisked NPV is the approval-case value, not rNPV divided by probability, because pre-launch spend is not probability-weighted.
- Corporate overhead is an expected value across Ulixa approval and failure and receives no further risk adjustment.
- Liquidity is bridged to 31 December 2026. Interest on cash is excluded from all cash flows.
- NOL savings are added once, outside the asset tabs.
- One 10.56% rate discounts everything.
- Vormatrigine and earlier programs are excluded: no value and no cost.

## Market-implied expectations

| | $M |
|---|---:|
| Fully diluted equity at $337.98 | 10,532 |
| Less net financial assets | (1,196) |
| Less tax assets | (112) |
| Plus PV of corporate overhead | 899 |
| Less other adjustments | (25) |
| Less relutrigine and elsunersen | (1,443) |
| **Market-implied Ulixa rNPV** | **8,656** |

- Ulixa's approval-case value in the model is $5.35B, so the implied probability is 162% with overhead and tax held at base, or 174% once they vary with approval.
- No approval probability reconciles the price to this model. At 100% the SOTP is $222 a share.
- At the model's 40%, the price needs roughly $10B of peak Ulixa sales, about four times the model's $2.5B (linear extrapolation of the revenue sensitivity). At certain approval it needs about 1.7 times.
- A reading above 100% does not prove overvaluation. The market may be underwriting larger Ulixa sales (William Blair and management both cite $10B), value for vormatrigine, or a lower discount rate.

## Ulixa failure case

| | $M |
|---|---:|
| Relutrigine and elsunersen rNPV | 1,443 |
| Revised corporate overhead NPV | (607) |
| Ulixa wind-down | (54) |
| Net financial assets | 1,196 |
| Revised tax asset value | 73 |
| **Residual equity value** | **2,050** |
| Per share | $65.79 |
| Versus current price | (80.5%) |

This is not a liquidation value or a floor. It still carries relutrigine at 45%, and a failed EMERALD readout in Q1 2027 would remove most of that.

## Sensitivities (implied share price)

| Ulixa PoS \ WACC | 8.56% | 9.56% | 10.56% | 11.56% | 12.56% |
|---|---:|---:|---:|---:|---:|
| 0% | 73.56 | 69.46 | 65.79 | 62.50 | 59.54 |
| 20% | 111.50 | 103.87 | 97.08 | 91.03 | 85.61 |
| 40% | 149.44 | 138.29 | 128.38 | 119.56 | 111.69 |
| 60% | 187.38 | 172.70 | 159.67 | 148.09 | 137.76 |
| 80% | 225.32 | 207.11 | 190.97 | 176.62 | 163.83 |
| 100% | 263.26 | 241.52 | 222.26 | 205.15 | 189.90 |

| Ulixa PoS \ Ulixa net revenue | 50% | 75% | 100% | 125% | 150% |
|---|---:|---:|---:|---:|---:|
| 0% | 65.79 | 65.79 | 65.79 | 65.79 | 65.79 |
| 20% | 79.50 | 88.29 | 97.08 | 105.88 | 114.67 |
| 40% | 93.22 | 110.80 | 128.38 | 145.96 | 163.54 |
| 60% | 106.93 | 133.30 | 159.67 | 186.04 | 212.42 |
| 80% | 120.64 | 155.80 | 190.97 | 226.13 | 261.29 |
| 100% | 134.35 | 178.31 | 222.26 | 266.21 | 310.16 |

The revenue table rescales Ulixa sales and every cost tied to sales, keeps R&D fixed and recomputes tax. No cell reaches the current price.

Other tests: corporate costs ±25% moves the price by about $7; $200M less cash by $6; 10% more shares by $12; no taxable income ever (no shields, no NOL value) gives $119.

## Direct answers

- **Share of value from Ulixa.** 60% of gross pipeline value and $68 of the $128.
- **Value if Ulixa permanently fails.** About $2.05B, $66 a share.
- **Approval probability the market underwrites.** Above 100% on these inputs, so the gap is about commercial size, not approval odds.
- **Commercial performance that justifies the price.** About $10B of peak Ulixa sales at 40%, or about $4.2B at certain approval.
- **Value supported by liquidity.** $38 a share, 30% of intrinsic value and 11% of the share price.
- **Value consumed by overhead.** $899M, $29 a share, a quarter of gross pipeline value.
- **Three most influential assumptions.** Ulixa capture and price (the repo case roughly doubles the SOTP); Ulixa approval probability ($31 per 20 points); relutrigine's EMERALD outcome ($44 a share at stake).
- **What would invalidate the short.** Approval with a broad label followed by paid persistence and capture near the repo case; a positive EMERALD; evidence that payers accept $75,000 or more without heavy step edits; a credible vormatrigine path. Any one of the first two closes much of the gap.

## Validation

`valuation_validation.py` rebuilds the SOTP from the Ulixa annual rows exported from the workbook (`ulixa_rows.json`) and the pipeline script. It matches the Excel tab to within $0.2M on every line and to the cent per share, and reproduces both sensitivity tables. The workbook's twelve model checks all pass. The workbook was recalculated in LibreOffice with the Ulixa dynamic-array cells held at Excel's saved values; it was not opened in Excel during the build.

## Open items

1. Decide which Ulixa case the workbook should carry; the conclusion moves more on that than on anything in this note.
2. Value vormatrigine or confirm the exclusion.
3. Replace the recalled G&A comparators with filed figures and refine the commercial-readiness split when the FY2026 10-K is out.
4. Refresh shares, awards and cash from the FY2026 10-K; check for a Section 382 study.
