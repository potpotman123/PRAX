# How many patients experience a meaningful benefit from ulixacaltamide?

**December 31, 2026 · Essential3 Study 1.** Retire the claim that ulixacaltamide failed an MCID test because its mean benefit was below 3 or 4.1 points. Praxis has evidence of patient-perceived benefit. The commercial uncertainty is how many patients who start treatment improve enough to stay on it.

## What the numbers measure

At Day 56, [Praxis reported](https://www.sec.gov/Archives/edgar/data/1689548/000168954825000100/prax-20251016.htm) adjusted mADL11 improvements of 4.3 on treatment and 1.7 on placebo. [The contrast](https://praxismedicines.com/wp-content/uploads/2026/08/Souza_AAN2026_E3-Study-1.pdf) was 2.57 points (95% CI 1.53–3.62). These mITT means cannot tell us how many individuals met a threshold. The placebo-adjusted benefit of about 1.5 at the average of Days 77 and 84 is a separate result. Day 84 alone is a different visit.

| Improvement | Evidence and interpretation |
|---|---|
| 1.25 | [Praxis AAN 2026](https://praxismedicines.com/wp-content/uploads/2026/08/Souza_AAN2026_E3-Study-1.pdf) derived a Day 56 cutoff using ROC and Youden's J. This selects the best combined sensitivity and specificity against a clinical improvement classification. [Investor Day slide 30](https://www.sec.gov/Archives/edgar/data/1689548/000168954826000091/praxis_investorxdayx2026030.jpg) plotted multiples of this within-patient threshold. I found no 1.5-point MCID on those slides. |
| 2 and 3 | [Essential1 at MDS 2023](https://praxismedicines.com/wp-content/uploads/2023/09/Giroux_MDS2023_E1_MSD_SUBMIT.pdf) discussed ≥2 and a half-SD of 2.035. [The August 2024 deck, slides 12–14](https://www.sec.gov/Archives/edgar/data/1689548/000168954824000086/praxiscorporatedeckaugus.htm) marked 2 on the patient anchor plot and analyzed ≥3 responders. A 2.035 cutoff can select ≥3 on integer changes. Avoid inferring that each number represents a change in the required drug effect. |
| 3 | In [Study 2, slide 9](https://praxismedicines.com/wp-content/uploads/2026/08/Farmer_AAN2026_E3-Study-2_Plenary.pdf#page=9), ≥3 improvement from baseline to the average of Days 49 and 56 selected stable responders. Of 80 randomized responders, 55% maintained response on drug vs 33% after withdrawal (p = 0.0369). This enrichment limits generalization to all starters. |
| 4.1 | [Ondo et al., 2026](https://pubmed.ncbi.nlm.nih.gov/42742622/) reanalyzed TRANQUIL, a peripheral nerve stimulation trial. They evaluated patient and clinician global ratings of minimal improvement vs no change and ROC cutoffs. mADL11 estimates spanned 1.0–4.1. ROC gave the lowest estimates and patient ratings the highest. Authors recommended 4.1 for mADL11 and 6.2 for a different composite, mADL. The abstract does not establish exact scoring equivalence or validate a between-arm cutoff in Essential3. |

A cutoff that separates overlapping groups can be smaller than the average change among patients reporting a small improvement. This is visible in the [Essential1 anchor plot](https://www.sec.gov/Archives/edgar/data/1689548/000168954824000086/praxiscorporatedeckaugus012.jpg). The [FDA PFDD 4 draft, pp. 28–30](https://www.fda.gov/media/166830/download) illustrates comparing treatment contrasts with a justified range of meaningful score differences under explicit assumptions, including stability across baseline severity. The 4.1 estimate exceeds even the upper end of the trial's Day 56 contrast CI and is a useful demanding benchmark. It cannot establish a binary failure. Conversely, the active mean of 4.3 cannot establish that most patients perceived meaningful benefit.

## Reconstructing the Study 1 responder plot

[Farmer AAN 2026 slide 12](https://praxismedicines.com/wp-content/uploads/2026/08/Farmer_AAN2026_E3-Study-2_Plenary.pdf#page=12) and [Investor Day slide 30](https://www.sec.gov/Archives/edgar/data/1689548/000168954826000091/praxis_investorxdayx2026030.jpg) label the population ITT. The analysis set does not specify the denominator at each visit. Study 1 bars and error bars closely match [participants with observed scores, slide 14](https://investors.praxismedicines.com/static-files/b934d94c-9b8a-443d-af6c-71ecb8d1441e#page=14). Counts below are inferred, subject to confirmation. All changes are improvements from baseline. Gaps are percentage points favoring ulixacaltamide.

| Day | Cutoff | Inferred active | Inferred placebo | Chart gap | Missing at placebo rate | Missing as nonresponse |
|---|---:|---:|---:|---:|---:|---:|
| 56 | ≥1.25 | 99/160 | 91/229 | 22.1 | 15.0 | 3.6 |
| 56 | ≥2.50 | 75/160 | 65/229 | 18.5 | 12.5 | 4.4 |
| 56 | ≥3.75 | 58/160 | 44/229 | 17.0 | 11.6 | 6.0 |
| 84 | ≥1.25 | 86/150 | 83/221 | 19.8 | 12.6 | 1.4 |
| 84 | ≥2.50 | 70/150 | 65/221 | 17.3 | 11.0 | 2.2 |
| 84 | ≥3.75 | 54/150 | 41/221 | 17.4 | 11.1 | 5.6 |

- The chart columns describe patients with measurements under the inferred denominators. Selection matters because 76/236 active and 8/237 placebo lacked Day 56 scores. At Day 84 those counts were 86 and 16. These are missing visits. [Study discontinuation](https://praxismedicines.com/wp-content/uploads/2026/08/Farmer_AAN2026_E3-Study-2_Plenary.pdf#page=14) over 12 weeks was 35.6% vs 5.6% among dosed patients.
- The middle scenario assigns missing participants in both arms the observed placebo response rate at that visit and cutoff. This is a simple binary assumption, distinct from the sponsor's model for continuous scores.
- The last scenario credits only documented responses among all 236 vs 237 randomized. At ≥3.75 on Day 56 this gives 24.6% vs 18.6%, with an illustrative 95% interval for the gap of −1.4 to +13.4 pp. Treating every missing score as failure can penalize active disproportionately. Neither sensitivity identifies the true response rate or bounds the true treatment effect. Neither retests the continuous primary endpoint.
- The ≥3.75 result is the nearest published bar to 4.1. It cannot determine the ≥4.1 gap. Do not substitute the [pooled ≥4-point TETRAS-ADL result](https://www.sec.gov/Archives/edgar/data/1689548/000168954826000091/praxis_investorxdayx2026033.jpg). That is a different scale. Stable proportions at two visits also cannot identify who responded at both.

**Counterevidence to a no-benefit claim.** Patient global change favored drug by 0.60 points at Day 56 (95% CI 0.39–0.81). Clinician severity change favored drug by 0.29 points (0.12–0.46). See the [AAN Study 1 poster](https://praxismedicines.com/wp-content/uploads/2026/08/Souza_AAN2026_E3-Study-1.pdf). The [MDS domain poster](https://praxismedicines.com/wp-content/uploads/2026/10/P643_Souza_MDS2026_E3-ADL-Domain-Analysis.pdf) reports a 36.5 pp advantage for at least minimal patient-reported improvement among observed Day 56 assessments. Differential attrition and possible functional unblinding warrant scrutiny, but cannot establish that the signal is spurious.

**Request from Praxis.** Arm-level unrounded counts at ≥3, ≥4, ≥4.1 and ≥5 at Day 56 and Day 84, including the number still taking drug and responding at both visits. Request post-discontinuation collection, the exact anchor categories, sensitivity and specificity, external validation and prespecified missing-data handling. Separate sustained response on treatment from outcomes regardless of discontinuation.

## Reproduction

[Script](ulixa_mcid.py) and [results](Ulixa-MCID.csv). In Python 3.8+ run `python3 ulixa_mcid.py --fit` and `python3 ulixa_mcid.py > Ulixa-MCID.csv`.

The script uses measured vertical coordinates of the AAN plot at 2048 × 1152 pixels. For each denominator from 1 to randomized N, round the three inferred counts and compare the predicted proportions and Wilson 95% limits with all nine coordinates for that arm and visit. Minimum root mean square pixel error selects the same four denominators as the independent visit table. Maximum absolute discrepancy across 36 coordinates is 0.48 pixels or less. Fixing the active denominator at 236 gives RMS errors of 8.0 and 9.5 pixels. The Wilson construction is inferred. Model-adjusted estimates or other interval methods cannot be ruled out. The unadjusted Newcombe intervals for documented response assume independent arms and fixed inferred counts, excluding digitization and missingness uncertainty.

## Global impressions and first-line positioning (2026-12-31)

[Exhibit 5 and source audit](Ulixa-first-line.md) compare daily function scores from baseline across separate studies. CGI-S remains a distinct outcome.

[Study 1 results](https://www.sec.gov/Archives/edgar/data/1689548/000168954825000100/prax-20251016.htm) and [MDS P649](https://praxismedicines.com/wp-content/uploads/2026/10/P649_Souza_MDS2026_E3-Study-1-Propranolol.pdf) show day 56 CGI-S mean change −0.41 vs −0.12 (difference −0.29, 95% CI −0.46 to −0.12, p=0.0007) and PGI-C scores 3.3 vs 3.9 (difference −0.60, p<0.0001). Severity change and direct ratings of improvement are different constructs. [P643](https://praxismedicines.com/wp-content/uploads/2026/10/P643_Souza_MDS2026_E3-ADL-Domain-Analysis.pdf) reports a 19.4 percentage point advantage in observed CGI-S improvement of at least one category. Avoid inferring individual benefit from mean changes.

In P649, patients on stable propranolol saw incremental mADL11 improvement of 3.00 points (p=0.0005) with ulixa vs placebo. No significant treatment interaction. Observed CGI-S response difference = 100 × (18/51 − 14/77) = 17.1 pp. PGI-C at least minimal improvement difference = 100 × (31/55 − 17/77) = 34.3 pp. Exploratory denominators exclude missing assessments. [Registry](https://clinicaltrials.gov/study/NCT06087276) excluded concomitant primidone.

[Legacy trials](https://pmc.ncbi.nlm.nih.gov/articles/PMC4681313/) and [MDS review](https://doi.org/10.1002/mds.70184) use heterogeneous measures. No matched CGI-S basis identified for ranking first-line efficacy. Separate add-on demand from generic displacement. [Management access assumptions](https://www.sec.gov/Archives/edgar/data/1689548/000168954826000091/praxis_investorxdayx2026054.jpg) include a possible propranolol step. Actual policy remains uncertain. No model changes.
