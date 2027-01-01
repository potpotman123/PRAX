# Baseline comparisons for essential tremor

[Exhibit 5](Exhibits.md#exhibit-5--how-much-did-scores-improve-over-placebo) · [Editable SVG](Exhibit-05.svg) · [High-resolution PNG](Exhibit-05.png) · [Source inputs and calculations](Exhibit-05.csv) · [Generator](ulixa_firstline.py) · Updated 1 January 2027

![Score changes over placebo using two denominators](Exhibit-05.png)

**What I would publish.** In Essential3, the gap between ulixa and placebo in mean improvement relative to baseline narrowed from about 14 percentage points at Week 8 to 8 at Week 12. Two small, shorter crossover trials reported larger numerical gaps on other daily function scales. Essential3 leaves the question of how ulixa compares with first-line drugs unanswered.

This two-panel exhibit supersedes the baseline-only chart. It uses selected placebo-controlled studies reporting **daily function** with a verifiable pretreatment score. The final row separately shows the clinician’s global severity assessment. The selection is illustrative. No pooled estimate, superiority test, regulatory inference or change to the revenue model follows from these percentages. The older studies enrolled few patients, each receiving several treatments, while Essential3 assigned separate groups. The visits, items, scoring, background medication and handling of missing assessments differ. For a directly randomized add-on comparison see [the propranolol subgroup](Ulixa-MCID.md#global-impressions-and-first-line-positioning).

## Two denominators

| Outcome | Scale | Active minus placebo improvement | Share of scale width | Difference in improvement from baseline |
|---|---:|---:|---:|---:|
| Propranolol, 2 weeks | 0–28 | 4.12 | 14.7% | 38.9 pp |
| Primidone, 4 weeks | 0–11 | 2.63 | 23.9% | 32.9 pp |
| Ulixa mADL11, Week 8 | 0–33 | 2.60 | 7.9% | 14.0 pp |
| Ulixa mADL11, Week 12 | 0–33 | 1.50 | 4.5% | 8.1 pp |
| Ulixa CGI-S, Week 8 | 1–7 | 0.29 | 4.8% | Unavailable |

The left panel divides the difference in point reductions by the maximum minus minimum score and multiplies by 100. It uses the published arm summaries throughout. Using the precise modeled ulixa Week 8 contrast of 2.57 instead of the 2.60 difference from rounded summaries gives 7.8%. The historical drug order reverses with the denominator, illustrating why the figure cannot establish relative efficacy.

Scale bounds come from Gironell Table 1, the [BMJ primidone evidence table](https://pmc.ncbi.nlm.nih.gov/articles/PMC4681313/), [Praxis mADL11 scoring, slide 10](https://www.sec.gov/Archives/edgar/data/1689548/000168954824000086/praxiscorporatedeckaugus.htm) and the [Essential3 registry](https://clinicaltrials.gov/study/NCT06087276). The October 2025 filing below gives CGI-S reductions of 0.41 and 0.12. The scale spans six points. Neither arm’s CGI-S starting score was verified, so the right panel and CSV leave this comparison unavailable.

## Source inputs

| Drug and visit | Measure | Active baseline | Active result | Placebo baseline | Placebo result | Active improvement | Placebo improvement | Gap (pp) |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| Propranolol, 2 weeks | TCRS part 3 | 10.69 | 5.50 final | 11.13 | 10.06 final | 48.6% | 9.6% | 38.9 |
| Primidone, 4 weeks | Functional score | 8.00 | 5.17 final | 8.00 | 7.80 final | 35.4% | 2.5% | 32.9 |
| Ulixa, Week 8 | mADL11 | 18.5 | −4.3 change | 18.4 | −1.7 change | 23.2% | 9.2% | 14.0 |
| Ulixa, Week 12 | mADL11 | 18.5 | −3.4 change | 18.4 | −1.9 change | 18.4% | 10.3% | 8.1 |

Each improvement is 100 × mean point reduction / that treatment's mean starting score. Subtract the two percentages before rounding to obtain a gap in percentage points (pp). The original inputs are rounded. For example, 100 × [(10.69 − 5.50)/10.69 − (11.13 − 10.06)/11.13] = 38.9364 pp. These ratios of group summaries do not measure the mean of individual percentage changes, percent of patients responding, or percent of function restored. The scores sum ordinal items. Even a different zero point changes the ratios.

## What the papers support

- **Propranolol.** [Gironell et al., Arch Neurol 1999, Table 1 and results, TCRS part 3](https://jamanetwork.com/journals/jamaneurology/fullarticle/774914). Sixteen completed a blinded crossover trial with a one-week washout. Nine had previously taken propranolol. Dosing reached 40 mg three times daily. The day 1 and day 15 assessments occurred before dosing. The examiner assessed speech, eating, drinking, hygiene, dressing, writing and work (0–28). The reported period-adjusted advantage was 4.50 points (p = .001), distinct from the raw difference in changes of 4.12. **Counterevidence in the same study:** the separate patient-rated disability scale (25–100) went from 42.50 to 36.87 vs 42.62 to 41.25. Its adjusted comparison was nonsignificant (4.48 points, p = .11). A nonzero floor makes raw percentage comparisons particularly sensitive to coding.
- **Primidone.** [Gunal et al., Neurol Sci 2000, publisher abstract](https://link.springer.com/article/10.1007/s100720070069) confirms a randomized four-period crossover with four weeks per drug and two-week washouts. The full publisher article requires access. The [original Table 1 reproduced by Université de Montréal, slide 27](https://biochimie.umontreal.ca/wp-content/uploads/sites/57/2021/08/Beaucageb%C3%A9lisle.pdf#page=27) gives a single baseline for the functional score. Both columns use this same 8.00. [Slides 25–26](https://biochimie.umontreal.ca/wp-content/uploads/sites/57/2021/08/Beaucageb%C3%A9lisle.pdf#page=25) describe 22 recruited, three excluded for nonadherence, and writing, feeding and social activity. The global rating is a separate row. The slide interprets p = .03 as change from baseline. No paired drug-versus-placebo p-value for the plotted gap was verified.
- **Ulixacaltamide.** [Praxis October 2025 Form 8-K, Study 1, including the double-asterisk footnote](https://www.sec.gov/Archives/edgar/data/1689548/000168954825000100/prax-20251016.htm) supplies the published rounded changes and defines Week 12 as the average of Days 77 and 84. [MDS 2026 P649, demographics and efficacy tables](https://praxismedicines.com/wp-content/uploads/2026/10/P649_Souza_MDS2026_E3-Study-1-Propranolol.pdf) supplies overall modified ITT baselines, 199 vs 233 analyzed from 236 vs 237 randomized. These include people receiving background therapy. [AAN 2026 Study 1](https://praxismedicines.com/wp-content/uploads/2026/04/Souza_AAN2026_E3-Study-1.pdf) reports the modeled 2.57-point contrast at Day 56. The reported tests on the original scales (p < .0001 and p = .0049) do not test these percentages or a change in efficacy over time. Differential missingness remains important.

## Why the earlier numbers differ

Dividing each study's published point contrast by the active baseline instead yields 42.1% for propranolol (4.50/10.69) and 13.9% for ulixa at Week 8 (2.57/18.5). The rounded Week 12 gap divided by 18.5 is 8.1%. The primidone table provides no comparable adjusted estimate. Exhibit 5 therefore uses the arm-level calculation throughout. No confidence intervals are inferred from marginal summaries because paired variability and model information are incomplete.

## Checking the earlier propranolol candidates

- [Jefferson, Jenner and Marsden 1979, p. 906, Table 2](https://pmc.ncbi.nlm.nih.gov/articles/PMC490362/?page=3) lists the four period-end scores in nine people. The [original scan](https://cdn.ncbi.nlm.nih.gov/pmc/blobs/ee3f/490362/c383d2ca2f80/jnnpsyc00090-0034.png) shows 10.7 under placebo and 6.6 under propranolol. Using 10.7 as a pretreatment score would relabel the placebo period.
- [Baruzzi et al. 1983](https://pubmed.ncbi.nlm.nih.gov/6338416/) reports clinical improvement and a nonsignificant manual skill result. The accessible abstract omits the pretreatment mean. The [BMJ review](https://pmc.ncbi.nlm.nih.gov/articles/PMC4681313/) gives changes of −2.58 and −1.08 but no verified denominator. The figure uses Gironell instead.
- [Cleeves and Findley 1988, Figure 2A](https://pmc.ncbi.nlm.nih.gov/articles/PMC1032864/?page=3) plots pretreatment clinician-rated hand tremor. The [performance and self-rating charts](https://cdn.ncbi.nlm.nih.gov/pmc/blobs/b753/1032864/5925e88963d8/jnnpsyc00538-0057.png) have no corresponding baseline. We excluded motor-only results from the daily function exhibit.

Run `python3 ulixa_firstline.py` to regenerate the CSV and SVG, or `python3 ulixa_firstline.py --png` with PyMuPDF installed to also render the PNG. The inputs are in DATA and the checks use full precision before display rounding.
