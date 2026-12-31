# Ulixa | What changes if Study 1 includes handwriting and both spirals?

**Audit conclusion · December 31, 2026.** The placebo-adjusted mADL11 benefit was about 42% smaller at the late assessment than at Week 8. The late assessment still favored ulixacaltamide (p = 0.0049). Applying the Phase 2b Day 56 experience with performance scoring leaves a modeled **1.26-point benefit at Week 12, conditional p ≈ 0.041**. All four historical visit comparisons stay below 0.05. A claim that adding back the tasks would have sunk the trial goes beyond the evidence.

**Two changes to keep separate.** Praxis chose the 11-item score between trials and changed the primary visit within Phase 3. Pairing the Phase 2b composite with the Phase 3 late visit creates a hypothetical endpoint. The original Phase 3 endpoint specified at interim used mADL11. The analysis below concerns the parallel-group Study 1 only.

| Assessment | Reported mADL11 benefit | Reported p | Expanded score scenario¹ | Assumed SE | Conditional p |
|---|---:|---:|---:|---:|---:|
| Week 8, Day 56 | 2.57 | 0.0000014 | 2.33 | 0.617 | 0.00016 |
| Week 12, mean of Days 77 and 84 | ≈1.50 | 0.0049 | 1.26 | 0.617 | 0.0410 |

¹ The scenario transfers the absolute difference in the two Phase 2b Day 56 contrasts and the ratio of their confidence interval widths. Positive benefits favor ulixacaltamide. All modeled p-values here and in the CSVs are two-sided normal approximations conditional on fixed assumptions. They omit transfer uncertainty and cannot substitute for a patient-level analysis. The 42% comparison uses mADL11 at both visits. It does not test a change over time.

## What the sources actually report

- **Phase 2b.** [Praxis patent, Figure 15, PDF p. 89](https://patentimages.storage.googleapis.com/3a/ad/b8/461a1a6c6f2cd8/WO2024182677A1.pdf#page=89) gives both adjusted contrasts at four visits. [Figure 14, p. 88](https://patentimages.storage.googleapis.com/3a/ad/b8/461a1a6c6f2cd8/WO2024182677A1.pdf#page=88) shows the models and groups (78 active, 38 placebo). On Day 56 the expanded score yielded 1.5764 points (p = 0.1262) vs. 1.8156 for the post hoc 11-item score (nominal p = 0.0421). This resolves the earlier 1.57 vs. [1.58](https://www.sec.gov/Archives/edgar/data/1689548/000168954823000056/prax-20230303.htm) discrepancy.
- **Which tasks?** [Example 1, Figures 10–14](https://patents.google.com/patent/US20250387382A1/en) identifies dominant-hand handwriting and **left and right** Archimedes spirals. [mADL11, slide 16](https://www.sec.gov/Archives/edgar/data/1689548/000168954823000126/praxisaugust2023corporat.htm) scores 0–33. [mADL, slide 15](https://www.sec.gov/Archives/edgar/data/1689548/000168954823000084/praxismay2023corporatepr.htm) scores 0–42. The 0.2392-point difference is between two fitted contrasts. It cannot isolate handwriting plus only the dominant-hand spiral. The covariance of the fitted contrasts is unavailable, so the difference itself has no established statistical significance. The two p-values test separate treatment contrasts.
- **Phase 3.** The [AAN Study 1 poster](https://praxismedicines.com/wp-content/uploads/2026/08/Souza_AAN2026_E3-Study-1.pdf) gives Day 56 benefit 2.57 (95% CI 1.53–3.62) and the exact displayed p. The [October 2025 8-K, Study 1 mITT table and double-asterisk footnote](https://www.sec.gov/Archives/edgar/data/1689548/000168954825000100/prax-20251016.htm) gives rounded improvements of 3.4 vs. 1.9 at the late average. [Slide 14](https://investors.praxismedicines.com/static-files/b934d94c-9b8a-443d-af6c-71ecb8d1441e#page=14) separately reports 1.3 at Day 77 and 1.6 at Day 84. Neither individual visit is the late average.
- **What is missing?** The [Phase 3 digital spiral analysis](https://praxismedicines.com/wp-content/uploads/2026/08/Petrou_AAN2026_Spirals.pdf#page=9) measured dominant-hand drawings at baseline, Day 56 and Day 84. It cannot supply clinician scores for both hands, handwriting or the Day 77 visit. An actual refit would need those scores, their joint distribution with mADL11, off-treatment follow-up, missingness and the analysis specification.

## How much depends on the historical visit?

The Phase 2b Day 56 comparison matches the Week 8 timing. Phase 2b had no corresponding randomized Week 12 comparison. To show dependence on the historical choice, each row carries **both** quantities from one visit. These are correlated observations in the same study. We assign no probabilities or weights.

| Essential1 visit | mADL11 benefit | Expanded benefit | Loss on adding tasks | CI width ratio | Modeled Week 12 benefit | Conditional p |
|---|---:|---:|---:|---:|---:|---:|
| Day 14 | 0.0668 | −0.0340 | 0.1008 | 1.083 | 1.40 | 0.0154 |
| Day 28 | 1.4404 | 1.1229 | 0.3175 | 1.082 | 1.18 | 0.0404 |
| Day 42 | 1.7417 | 1.7731 | −0.0314 | 1.133 | 1.53 | 0.0112 |
| Day 56 | 1.8156 | 1.5764 | 0.2392 | 1.157 | 1.26 | 0.0410 |

**Day 42 slightly favored adding the tasks.** Using the largest loss from Day 28 alongside the widest relative interval from Day 56 would combine inputs never observed together. The effect and precision need not transfer across doses, populations or time.

**Method.** Divide the Week 8 CI width by 2 × 1.96. For Week 12 divide the approximate benefit by the normal quantile at 1 − 0.0049/2. Both imply a starting standard error (SE) near 0.533. Subtract the chosen historical loss and multiply the SE by the ratio of the historical CI widths, assuming similar critical values. For Day 56 that ratio is 4.05 / 3.50. Calculate the normal tail area using the new benefit divided by the new SE. The [performance scenarios](Ulixa-performance.csv) also vary one input at a time.

**Distance to 0.05.** At the Day 56 width ratio, the late benefit would need to fall by 0.291 points to reach the positive 5% cutoff. The assumed loss is 0.239, leaving 0.052 points. Holding that loss fixed, the SE would have to rise 20.7% over mADL11, compared with the historical 15.7%. A proportional loss instead gives 1.30 points and p ≈ 0.035. These small differences illustrate why precision assumptions matter.

## What if the missing-data assumptions also change?

[Investor Day, slide 35](https://www.sec.gov/Archives/edgar/data/1689548/000168954826000091/praxis_investorxdayx2026.htm) gives **Day 56 ITT** effects of 2.57 for observed-data MMRM, 2.12 for placebo-based copy reference (CR) and 1.41 for baseline observation carried forward (BOCF). The late table is **mITT**. We found no corresponding late ITT analysis for either score. The following asks how large the benefit would be **if** the same relative change applied. It does not recover missing patient outcomes.

| Week 12 scenario | mADL11 alone | Plus absolute Day 56 task effect | Plus proportional Day 56 task effect instead |
|---|---:|---:|---:|
| Starting late contrast | 1.50 | 1.26 | 1.30 |
| Apply full Week 8 CR ratio | 1.24 | 1.00 | 1.07 |
| Apply full Week 8 BOCF ratio | 0.82 | 0.58 | 0.71 |

Only the starting 1.50 comes from the reported late arm means. **The 1.24 and 0.82 scenarios exclude the performance items.** Multiply 1.50 by 2.12/2.57 or 1.41/2.57. Then either subtract 0.2392 or multiply by 1.5764/1.8156. Each assumes the change in scoring and the change in missing-data handling can be separated. That assumption is untested. The different score ranges also preclude carrying a clinical threshold from one scale to the other without validation.

The [combined stress tests](Ulixa-combined.csv) vary how much of the Day 56 relative change carries over (none, half or all). One calculation holds the SE fixed across missing-data methods after applying the task multiplier. Another also transfers the corresponding fraction of the relative Day 56 CI width change (CR 1.92/2.09, BOCF 1.77/2.09). The CSV gives the break-even SE for each effect. These scenarios illustrate sensitivity and carry no likelihood weights.

**Why the combined scenarios cannot establish failure.** With full CR attenuation, using the Day 56 task comparison gives conditional p ≈ 0.106 at fixed SE across methods. Using Day 42 instead gives p ≈ 0.036. Even with the same performance comparison, applying half the CR attenuation and the proportional Day 56 task effect gives p ≈ 0.054 or 0.045 depending on the SE assumption. The sign of this conclusion depends on choices the Phase 3 data do not resolve.

## Audit trail and reproduction

[Original calculation](https://github.com/potpotman123/PRAX/commit/0b0b747e84e117b3dbdaf70b63ced0a9ac1f82f6) reproduced line for line. This version supersedes its rounded Week 8 figures and its p-derived Phase 2b width proxy. The earlier Week 12 p ≈ 0.0404 becomes ≈0.0410. Week 8 moves from 2.36 to 2.33 modeled points.

The old extra 0.25-point shift weighted 49/199 missing active mITT visits at each late time. This is a share of **visits**, with unknown patient overlap. The primary analysis excluded patients without post-baseline efficacy data. Applying the share to a new score assumes identical missingness and linear weighting. It cannot reproduce an ITT tipping point. We retain it only as a rounding diagnostic.

Varying the late means (±0.05 each), late p (±0.00005), historical contrasts (±0.00005 each) and historical CI endpoints (±0.005 each) at their display limits gives conditional p ≈ 0.037–0.045 before that extra shift and **0.047–0.058 after it**. The starting SE is recalculated in every case. These are mechanical corner checks, not confidence intervals. The shifted result can cross 0.05 from rounding alone.

Run from the repository root with Python 3.8+ and the standard library.

```sh
python3 ulixa_performance.py > Ulixa-performance.csv
python3 ulixa_performance.py --combined > Ulixa-combined.csv
python3 ulixa_performance.py --rounding
python3 -B -m unittest test_ulixa_performance
```
