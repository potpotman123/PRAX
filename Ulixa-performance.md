# Ulixa • What if Study 1 had retained handwriting and both spirals?

**The Phase 2b pattern would leave a strong Week 8 result and a much narrower margin at Week 12.** Applying the same absolute reduction in benefit and proportional increase in standard error (SE) gives nominal p ≈ 0.00013 and 0.0404, respectively. Both clear 0.05. The Week 12 scenario combines a Phase 2b score with the original Phase 3 timing. Praxis never tested that combination as the original Phase 3 primary endpoint.

| Essential3 Study 1 mITT | Reported mADL11 benefit | Reported p | Modeled composite benefit | Modeled SE | Approx. p |
|---|---:|---:|---:|---:|---:|
| Week 8 (Day 56) | 2.60 | <0.0001 | 2.36 | 0.618 | 0.00013 |
| Week 12 (mean of Days 77 and 84) | 1.50 | 0.0049 | 1.26 | 0.615 | 0.0404 |

Benefits are points favoring Ulixa over placebo. Only the first two numeric columns are trial results. The modeled p-values condition on assumed effects and SEs and omit uncertainty in transferring them across trials.

## Inputs and method

1. [Praxis patent application, Figures 8 and 10–14](https://patentimages.storage.googleapis.com/3a/ad/b8/461a1a6c6f2cd8/WO2024182677A1.pdf#page=48) reports Essential1 Day 56 results. The original mADL included dominant-hand handwriting and left- and right-hand Archimedes spirals. Benefit was 1.57 (p = 0.126) versus 1.81 (nominal p = 0.042) after removing those items post hoc. The difference between adjusted contrasts is a proxy for their joint contribution. Individual item effects cannot be isolated from these two numbers.
2. For two-sided p, approximate SE as absolute benefit divided by the standard normal quantile at 1 − p/2. The two Phase 2b SEs are 1.026 and 0.890. The main scenario subtracts 0.24 points and multiplies SE by 1.153. The ratio reflects the fitted analyses, including covariance and any adjustment differences.
3. [Study 1 slide 14](https://investors.praxismedicines.com/static-files/b934d94c-9b8a-443d-af6c-71ecb8d1441e#page=14) gives a Day 56 interval of 1.5–3.6, implying SE ≈ 2.1/3.92. The [topline table and footnote](https://ir.praxismedicines.com/node/10676/pdf#page=2) give 3.4 versus 1.9 points of improvement and p = 0.0049 for the original late average, implying SE ≈ 0.533. Day 84 alone showed 1.6 points.
4. Compute two-sided normal tails at absolute modeled benefit divided by modeled SE. The [CSV](Ulixa-performance.csv) includes a normal approximation for the starting values. Praxis reports only a bound for the Day 56 p-value.

## What drives the Week 12 result?

| Assumption | Approx. p |
|---|---:|
| Subtract 0.24 points only | 0.0181 |
| Raise SE by 15.3% only | 0.0147 |
| Raise SE and reduce benefit proportionally by 13.3% | 0.0343 |
| Raise SE and subtract 0.24 points | 0.0404 |
| Raise SE and subtract 0.35 points | 0.0613 |

At the higher SE the break-even reduction is about 0.295 points. The gap of 0.055 points from the main assumption is small relative to source rounding and cross-trial uncertainty.

**Separate missing-outcome stress test.** Slide 14 shows 150 of 199 Ulixa mITT patients at each late visit. With equal visit weights, 49/199 is the absent share of patient-visits. The counts cannot identify the patients missing both visits. Subtracting (49/199) × δ from 1.26 while holding SE fixed gives p ≈ 0.051 at δ = 0.25 and a nominal threshold near 0.23. This assumes unchanged placebo scores and the same missingness for the expanded composite. It cannot reproduce a repeated-measures model or an ITT imputation analysis. The threshold is too sensitive to rounding to support a claim of trial failure.

The Phase 2b estimate comes from Week 8 only. Neither its persistence nor the Phase 3 joint distribution of functional and performance scores is known. The [Phase 3 digital spiral analysis](https://praxismedicines.com/wp-content/uploads/2026/08/Petrou_AAN2026_Spirals.pdf#page=9) cannot supply the missing clinician scores. A direct test requires matched item scores, visit histories, missingness and analysis specifications.

## Reproduce

Run `python3 ulixa_performance.py > Ulixa-performance.csv` from the repository root with Python 3.8+ and the standard library. The last column is benefit minus 1.96 SE (using the unrounded normal quantile).
