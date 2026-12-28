# Commercial thesis and scenario history

[Latest worksheet assumptions and valuation](Ulixa-current.md) supersede conflicting historical inputs below.

[Sum-of-the-parts valuation summary](SOTP/Valuation-Summary.md) · 28 December 2026 · supersedes the $2.5B other-asset placeholder, the flat 45% cash margin and the illustrative probability trees below for the current workbook.

[US launch WAC evidence and comparable drug prices](Ulixa-launch-WAC.md) · 26 December 2026 · $75,000 annual list price assumption, conditional on launch.

The [interactive model](PRAX-model.html) assumes approval. Its $339.62 reference is the December 21, 2026 close used in the draft. All inputs below are working estimates. Refresh before use.

## Reverse valuation

At steady state, annual paid starts times mean paid years gives average active patients. Multiplying by annual net revenue per patient gives sales. During launch use monthly initiation cohorts and survival curves instead.

| Variable | Illustrative base | Approximate hurdle at reference price |
|---|---:|---:|
| Target clinicians | 19,000 | 19,000 |
| Active fraction | 50% | 50% |
| Annual starts per active clinician | 4 | 6.05 |
| Annual paid starts | 38,000 | 57,455 |
| Paid months | 18 | 18 |
| Average paid patients | 57,000 | 86,182 |
| Annual net revenue per patient | $45,000 | $45,000 |
| Mature sales | $2.565B | $3.88B |

The draft slow, base and strong cases yielded approximately $105, $262 and $567 per share. The base uses $2.5B for other assets, 45% cash margin and 12% discount rate. Audit the model's 29.192176M share count, cash adjustment, burn, launch ramp, exclusivity and dilution before treating any output as a price target. One price cannot identify both approval odds and conditional peak sales.

## Preserve the competing hypotheses

The initial 70% failure suggestion was exploratory. A separate example assigned 24% to a CRL requiring another pivotal trial ($90), 16% to a fixable CRL ($170), 30% to weak commercialization ($150), 18% to moderate sales ($300) and 12% to a strong launch ($600). Weighted value is $219.80. These illustrative prices are independent of the HTML presets.

The stronger bear hypothesis below asks about no foreseeable approval, including after resubmission. Define a specific horizon before estimating it.

| Outcome | Stress weight | Assumed peak sales |
|---|---:|---:|
| No approval within horizon | 60% | $0 |
| Weak commercial outcome | 20% | $500M |
| Moderate | 15% | $2.5B |
| Strong | 5% | $7B |

Weighted peak sales equal $825M. This is neither a present value nor a calibrated forecast. Include delayed approvals, the cost of additional trials and a high-approval stress case (70–80%). A short can lose on the decision even if subsequent sales disappoint.

## Evidence that would change the thesis

- Quantify starts after step therapy with propranolol or primidone, prior authorization, denials, abandonment and bridge supply. Gross-to-net deductions depend on payer mix, rebates, assistance and distribution. Oral administration does not ensure small discounts. Reconcile proposed list prices with actual realized revenue.
- Measure persistence through titration, dizziness, cognitive symptoms and loss of benefit. Separate free starts from paid refills and discontinuation from missing follow-up. Check for durable responders even if average effects look modest.
- Robust Week 12 results after withdrawal, broad access, high paid conversion and durable refills weaken the short. Restrictive coverage, low net prices and short persistence strengthen it. Compare observed patient-months with the hurdle over four to eight quarters.
- Before drawing a trading conclusion, test launch upside, borrow cost, decision-day gaps, other asset catalysts and the effect of financing.

## Ulixa post-2050 residual value | 26 December 2026

Include one declining cash flow tail if 2050 free cash flow is positive and the brand remains viable. At end-2026, using the reported ~$500m of 2050 revenue and illustrative 45% after-tax FCF margin, 12% discount rate and 16% annual FCF decline, terminal value at end-2050 = 225 × 0.84/(0.12+0.16) = $675m. PV = 675/1.12^24 = $44.47m before approval weighting. A 20% relative annual drop in brand share, 2.5% WAC increases and ~2% molecule volume growth imply ~16.4% net sales erosion with constant GTN. Use actual normalized late-year FCF growth if available. If ex-US economics differ separate them. Use 2051 cash flow as numerator, no second generic haircut, risk-weight once. Zero growth gives ~$124m PV as a check. [Terminal value and discounting](https://pages.stern.nyu.edu/~adamodar/pdfiles/valonlineslides/session9.pdf).

## 26 December 2026 | User worldwide Ulixa revenue, quick DCF

2027–2050 USD millions in order: 192, 714, 1389, 2048, 2655, 3233, 3757, 4223, 4654, 5061, 5450, 5828, 6197, 6563, 5352, 2361, 1862, 1548, 1285, 1083, 863, 715, 648, 479. End-2026 PV = 45% × NPV(12%, revenues) = $9,463.11m plus $42.60m PV of declining perpetuity (479 × 45% × 0.84 / 0.28 / 1.12^24). At 35% approval and zero failure value, $3,327m. [Q3 2026 filing](https://www.sec.gov/Archives/edgar/data/1689548/000168954826000089/prax-20260930.htm) common plus pre-funded = 27,948,243 + 704,225 + 221,238 + 318,470 = 29,192,176. $113.97/share excluding other dilution. Flat margin ignores launch ramp and incremental failure costs.

## Proposed company model | 27 December 2026

Build the SOTP first, then explicit asset cash flows and a 2027–31 financing check. The $113.97/share estimate is provisional. Replace the flat 45% cash margin with direct product costs, launch costs, taxes and reinvestment before separately deducting unallocated overhead. Weight costs by probability of incurrence and separate delayed launch from permanent failure. Combine asset rNPVs plus valuation-date net cash less remaining corporate costs and other claims, then divide by consistent diluted shares. Test runway under actual outcome paths. Do not deduct cash burn a second time. [Edison example, exhibit 3](https://www.edisongroup.com/research/recce-pharmaceuticals-r327-progressing-in-rapid-infusion-study/32630/) · [Phase-cost treatment](https://ascpt.onlinelibrary.wiley.com/doi/10.1111/cts.70721)

## Ulixa ET operating assumptions | 27 December 2026

The [operating bridge and Excel formulas](Ulixa-operating-drivers.md) replace the provisional flat 45% margin for the supplied sales curve. First-year COGS is 5%, then 3% of net product sales. [Reproduce annual operating cash flow](ulixa_operating.py) before shared overhead, probability weighting and discounting. The earlier per-share illustration remains a historical shortcut.

### Earlier Excel build | 27 December 2026

The [benchmark operating assumptions](Ulixa-ET-opex.md) and [Excel schedule](outputs/ulixa-et-20261227/Ulixa-ET-Operating-Drivers.xlsx) document the earlier 40% worksheet. The workbook ends at conditional product free cash flow. Keep the discount factor in the main valuation file.

The latest user worksheet shows 40% approval probability and COGS of 5%, 4%, 3% and then 2% from 2030. These supersede the 35% and 5%/3% in the prior illustration for the user's Excel case only. The historical operating script remains a separate benchmark. The worksheet uses a 27 December 2026 valuation date. After gross profit deduct direct ET R&D, selling and marketing, and any separate outbound royalties to reach product EBITDA, then deduct separately modeled depreciation to reach product EBIT. Keep shared overhead at company level. [Praxis Q3 2026 10-Q, MD&A](https://www.sec.gov/Archives/edgar/data/1689548/000168954826000089/prax-20260930.htm) includes commercial readiness in G&A. Reconcile that overlap before using a corporate cost baseline.

### Probability and timing in the Ulixa SOTP

Calculate each outcome's after-tax unlevered cash flow first. With a common time discount factor, expected PV for a year equals (40% × approval FCF + 60% × failure FCF) × discount factor. Order of the two multiplications is immaterial. Weight an approval-only cash flow once. Include contractual spending common to both paths in each path or deduct it separately once at full cost. Keep conditional tax effects inside the outcome when they differ. [Analysis Group, biotech asset valuation](https://www.analysisgroup.com/globalassets/insights/publishing/2024-biotech-asset-valuation-methods.pdf#page=7).

Needham's CAMP4 example for 2038 visibly reconciles as 335 − 27 − 3 − 107 = 198 EBIT, then 158 FCF × 0.35 ≈ 55 PV ($M). No separate 25% multiplier is visible from the displayed income statement to PV. A screenshot alone cannot confirm the upstream revenue formulas.

### Corporate tax benefit from losses

[Praxis FY25 10-K, income taxes](https://www.sec.gov/Archives/edgar/data/1689548/000168954826000029/prax-20251231.htm) discloses $657.2M federal loss carryforwards, of which $649.5M carry forward indefinitely and $7.7M expire in 2035–37. At 21% the undiscounted potential federal benefit is $138.012M before utilization constraints. Refresh the opening balance for 2026. Keep tax credits separate. [Section 172](https://www.law.cornell.edu/uscode/text/26/172) generally caps the use of post-2017 federal losses at 80% of eligible positive income after older losses. Ownership changes may impose further limits. Needham's displayed CAMP4 schedule appears to accumulate 80% of EBIT losses and consume the pool against 100% of positive EBIT, a simplified proxy. For PRAX estimate cash taxes with and without existing NOLs by outcome at company level and add the expected discounted savings once if asset models already use normalized tax.

### End of annual Ulixa forecast

For the current layout sum E41:AB41 (2027–50), excluding historical 2026 burn. The 2045–50 revenue decline from $1,285M to $479M implies 17.91% annual erosion ($1,083M is 2046). Keep the prior −16% residual FCF assumption as an approximation if margins stabilize, excluding one-time releases. To value the residual use the normalized risk-weighted 2050 cash flow times (1+g)/(r−g) times the 2050 discount factor. Add the result once to the explicit forecast PV and carry the asset value into SOTP. [Negative growth example](https://pages.stern.nyu.edu/~adamodar/pdfiles/blog/TermValueMyth4.pdf).

A $419M end-2050 risk-adjusted terminal value at an illustrative 9% rate and −16% growth implies $124.70M of risk-adjusted 2050 FCF. Its PV on Dec 27, 2026 is $52.91M under the worksheet timing convention.

### Ulixa ET revenue driver summary

Conditional 2040 peak using the latest patient screenshot and pricing assumptions. About 2.339M diagnosed, 608k inadequately controlled and 819k untreated. Annual decision rates of 35% and 10%, then respective capture of 30% and 8%, imply 70.4k new prescriptions and 49.3k paid starts at 70% conversion. The cohort model generates 78,130 paid patient-years including prior cohorts, 3.34% of diagnosed ET. $75,000 × 1.025^13 × (1 − 35%) = $67,202 net per paid US year. US sales of $5.251B and an inferred incremental $1.312B reconcile to $6.563B worldwide. The implied multiplier is also about 1.25 in 2027 and 2028. If that represents foreign sales it conflicts with a delayed 2029 rollout. Check the live formula before attributing the uplift. At the launch net price with no foreign contribution, 2040 volume still generates $3.81B. $1B US sales at launch net pricing requires 20,513 paid patient-years.
