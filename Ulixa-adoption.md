# US Ulixa adoption | 25 December 2026

[Latest worksheet assumptions and valuation](Ulixa-current.md) supersede conflicting historical inputs below.

Conditional on launch in 2027. This supersedes the commercial curve in [earlier research](Ulixa-model-assumptions.md). The earlier document retains the empirical work on the funnel and switching. No probability of regulatory success is embedded.

[Excel layout](Ulixa-Excel-rows.csv) · [Annual data](Ulixa-adoption.csv) · [Recalculate with Python 3](ulixa_adoption.py)

In the Excel layout, format rows 2–9 as percentages. Rows 4–6 are physician choice before generic substitution. Multiply rows 7–9 by the corresponding segment populations in thousands to reproduce rows 10–12. Row 13 sums the three. Multiply row 13 by annual net price in dollars and divide by 1,000 for US sales in millions. Paid duration already measures covered months. Applying another access, adherence, persistence or generic haircut would reduce volume twice.

## Current acquisition inputs | 26 December 2026

Decision-time classification. Hold 35% annual treatment changes × 30% mature capture for inadequate control. Stable, tolerant patients have zero direct starts. Untreated starts use 10% × 8%. The latter rounds the 8.13% estimate below, with equal decision rates across untreated histories assumed. Untreated annual physician shares are 2%, 4.8%, 6.4%, 7.2%, 7.6%, then 8% from 2032. The older 2% × 10% and 10% × 5% rows below are historical only.

Excel rows 14–20 show written starts excluding current users, conversion, paid starts, opening active, stops, closing active and annual average active molecule users (k). Apply 70% once to new written starts. Carry closing users to next year's opening. Stops include exits by new patients. Assume 15 paid months on average with exponential retention. These are provisional, not observed launch data. Apply brand share once to row 20 to get row 13.

[Optional generic substitution check](Ulixa-LOE-Excel.csv) uses the same updated molecule volume. Run ulixa_loe.py after ulixa_adoption.py. [IQVIA slide 26](https://accessiblemeds.org/wp-content/uploads/2025/10/GRxBiosims-2025-PPT-Scott-Biggs.pdf#page=27) supplies approximate monthly uptake for 2019–23. The 20% annual relative brand decline beyond month 12 is judgement. This separate check leaves the original generic curve in the main CSV unchanged.

## Treatment history and weighting

Weights refer to switches or add-ons among inadequately controlled or intolerant patients. Assign the most advanced applicable history once. A combination failure takes precedence over failure of both drugs separately. No observed US cross-tab was found. These are the working hypotheses from the side discussion.

| History | Decision mix | Bear Rx | Base Rx | Bull Rx | Base contribution |
|---|---:|---:|---:|---:|---:|
| One first-line drug failed, either propranolol or primidone | 50% | 5% | 15% | 30% | 7.5 pp |
| Both failed separately | 30% | 20% | 40% | 60% | 12 pp |
| Combination failed | 10% | 25% | 50% | 70% | 5 pp |
| Multiple additional therapies failed | 10% | 35% | 60% | 80% | 6 pp |
| Weighted | 100% | 14.5% | 30.5% | 48% | 30.5 pp |

Use rounded 15% / 30% / 50% scenarios. These are prescription shares, with no probability weights across scenarios. Moving 10 pp of the mix from one failure to both raises base choice by 2.5 pp. More prior failures can also select for patients who respond poorly to any treatment.

| Inadequate segment scenarios | Bear | Base | Bull |
|---|---:|---:|---:|
| Annual decision intensity | 35% | 35% | 35% |
| Prescriber share | 15% | 30% | 50% |
| Paid conversion | 50% | 70% | 90% |
| Paid months | 9 | 15 | 24 |
| Static paid penetration after excluding current users | 1.93% | 8.41% | 23.95% |

The earlier screenshot used 60/75/90% conversion and 12/18/30 months. Its base implied 11.81% before removing active users and 10.56% after. The revised case trims access and duration to reflect payer friction and uncertain persistence. Neither set is observed commercial data.

## Other segments (historical assumptions)

Use pre-Ulixa status to define mutually exclusive pools. A patient who changes drugs remains attributed to the original source group for the duration of that episode.

| Source group | Annual decisions | Mature Rx choice | Reasoning and sensitivity |
|---|---:|---:|---|
| Inadequate | 35% | 30% | Latest worksheet overrides 30% annual decisions in the earlier note. Switch studies include new users across control levels. |
| Adequate | 2% | 10% | Only switches or additions, excluding simple dose changes. Model 75% with routine substitutions at 5% choice and 25% with emerging tolerability or control problems at 25%. Test 0–20%. |
| Untreated | 10% | 5% | Model 80% generic-first candidates at 2.5% choice and 20% returning after prior difficulty at 15%. Test 0–15%. |

These illustrative splits make the judgement explicit. The untreated pool includes previous users. Test higher capture if many have exhausted generics. Stable patients seldom switch, but conditional on a change they already have treatment experience. With the same 70% paid conversion and 15 months across segments, 2040 contributions are 50.10k, 1.56k and 3.49k. Zero adoption in both smaller groups removes 9.1% of peak volume.

## Evidence and limits

- [IETF 2026 advisory, Table 3](https://eguideline.guidelinecentral.com/i/1380755-essential-tremor-advisory-2026-update/7) supports alternative first-line agents and combining them after inadequate monotherapy. [US claims, Figure 7](https://pmc.ncbi.nlm.nih.gov/articles/PMC9618517/) document differences by prescriber and established use of both agents. Neither establishes future Ulixa choice.
- [Praxis Investor Day, slide 40](https://www.sec.gov/Archives/edgar/data/1689548/000168954826000091/praxis_investorxdayx2026.htm) reports 36% mean adoption intent across physicians’ ET patients. Different denominator, hypothetical access. It cannot validate 30% of changes.
- [Grabowski et al. 2021](https://pubmed.ncbi.nlm.nih.gov/34253119/) found 18% average branded unit share one year after generic entry for higher-sales products in 2017–19. This informs the cliff. Exact year, within-year timing and long tail are scenarios.

## Source of the adoption ramp

The six ramp factors are analyst judgement. [Earlier comparator work](Ulixa-model-assumptions.md#how-much-of-the-market-can-ulixa-win) used Nuplazid to inform an earlier mature share of 15%. The current 30% comes from the history mix above. Ingrezza total prescriptions including refills served as a volume check only. Year-three volume as a fraction of year six was 132,700 / 262,900 = 50.5% for Ingrezza and 24.58 / 43.84 = 56.1% in the revised Ulixa model. Neither comparison measures physician choice among eligible ET decisions. Keep the ramp labelled as assumed.

## Calculation

US population in thousands = 342471 × 1.008^(year − 2026). Diagnosed = population × 2.6% × (20% + 0.25 percentage points annually from 2026). Split 26/39/35%. Ramp physician choice to 25/60/80/90/95/100% of mature share in 2027–32 and hold. No pre-LOE erosion assumed.

Treat annual decisions as event rates per off-treatment patient-year, spread uniformly. For each segment let a = decision rate × Rx share × paid conversion. Active paid equivalents A change at a × (pool − A) − (12/15) × A per year. Start at zero and carry the ending balance forward. Use the exact time average over each year with a constant annual pool. Restarts allowed, no explicit mortality or migration model. Exponential duration simplifies early attrition. Static penetration = a/(a + 12/15). Growing pools dilute the annual average to 8.24% versus 8.41% static for inadequate control.

Assume mid-2041 generic entry including the user's PTE scenario, not a verified patent date. Apply annual brand retention to all molecule exposure including refills once. For 2041–50 use 75/20/10/7.5/5/4/3/2.5/2/1.5%. Treat post-entry physician choice as molecule choice. No further erosion of molecule demand is assumed.

### Evidence check on the two smaller segments | 26 December 2026

No directly measured conditional capture rates identified. The 75/25 and 80/20 submixes above illustrate judgement and supply no independent validation. [Williams et al., MDS 1558](https://www.mdsabstracts.org/abstract/characteristics-and-treatment-patterns-of-patients-newly-diagnosed-with-essential-tremor-a-retrospective-claims-database-analysis-in-the-us/) identifies propranolol as the leading first-line choice, with no Ulixa-specific data. Praxis slide 40 gives aggregate intent. Neither establishes the ordering of capture among actual switchers versus starters. Keep 10% and 5% as explicit placeholders only. Under the fixed mix, their combined gross prescription contribution at maturity before active-user exclusions is (0.39 × 0.02 × 0.10 + 0.35 × 0.10 × 0.05) / (0.26 × 0.35 × 0.30 + 0.39 × 0.02 × 0.10 + 0.35 × 0.10 × 0.05) = 8.48%.

### Stable patients | 26 December 2026

For a decision-time classification, recommend zero direct starts from patients who remain well controlled and tolerant. Count loss of efficacy or new intolerance once in the high-need pool when the treatment decision occurs. Do not add an extra flow to the existing fixed 40% if it already represents that pool. [US Adelphi CO105](https://www.valueinhealthjournal.com/article/S1098-3015%2824%2900308-5/fulltext) reports overlapping reasons in 140 documented first-line stops, 85% efficacy and 42% tolerability. No stable-patient switch rate follows from these data. The existing 2% × 10% in the historical projection represents a start-of-year classification. Removing that term reduces mature gross starts by 2.55% before active-user exclusions, all else equal.

### Untreated mix check | 26 December 2026

[US Adelphi ET DSP 2021, Work and Activity Impairment, Table 1](https://pmc.ncbi.nlm.nih.gov/articles/PMC12227076/) reports 349 currently prescribed, 39 never and 32 previously prescribed out of 420. Among 71 currently untreated, 45.1% previously prescribed. Using the stock mix as a proxy for starts assumes equal annual initiation and restart rates. Keeping illustrative 2.5% and 15% choice yields (39 × 2.5% + 32 × 15%)/71 = 8.13%. Prior use need not mean failure. At that mix 5% overall requires 8.05% choice on restart if first starts remain at 2.5%. The initial 80/20 split was assumed. Keep 5% labelled a judgement. No forecast change.

### Retention calibration | 26 December 2026

Proposed refinement only. Existing CSV uses constant hazard, mean 15 months (82% at month 3, 45% at month 12). [Essential3 slide 25](https://www.sec.gov/Archives/edgar/data/1689548/000168954825000100/prax-20251016.htm) reports 83/233 study discontinuations including 63 drug-related adverse-event discontinuations. [Investor Day slide 32](https://www.sec.gov/Archives/edgar/data/1689548/000168954826000091/praxis_investorxdayx2026.htm) reports outcomes for 68 assessed extension participants, not a retention denominator. [Becktepe §3.3](https://www.frontiersin.org/journals/neurology/articles/10.3389/fneur.2025.1580919/full) implies conditional year-two first-line retention of 18.1/28.1 and 16.4/24.6. Switches count and German first-line experience may differ from US Ulixa.

Model 65% at 3 months as trial proxy, 35% at 12 months as judgement and 60% annual conditional retention thereafter. These are calibrated to preserve about 15 months, not independent validation. With log-linear survival between anchors the mean is 3*.35/ln(1/.65)+9*.30/ln(.65/.35)+12*.35/ln(1/.60)=15.02 months. No further discontinuation haircut. With uniform annual starts, average survival over months 0–12 is 56.66%, months 12–24 is 27.41% and later weights decay by 0.6 annually. Year-end active = .566585 × current starts + .274066 × prior starts + .60 × (prior closing active − .566585 × prior starts). Stops = opening + paid starts − closing. Revenue uses average exposure, not closing headcount.

### Annual revenue shortcut | 26 December 2026

[Study 1 release](https://www.sec.gov/Archives/edgar/data/1689548/000168954825000100/prax-20251016.htm) reports 35.6% study discontinuation over 12 weeks. The week 8 endpoint is distinct. For a simple annual alternative to the CSV, assume uniform paid starts and the proposed 65%/35%/60% persistence curve above. For paid starts S, annual paid patient-years from current starts = 0.330 S(t), prior starts = 0.385 S(t−1), older starts = 0.2146 S(t−2) + 0.60 × prior year's older starts contribution. Use zeros before launch. These are calendar-year exposure weights from averaging the survival integral over start dates. The third weight equals 0.35 × (0.4 / −ln(0.6))². Sum gives about 1.25 years per start across all years. Apply brand share and annual net price once. This shortcut is for revenue only and does not yield stop counts. No change to generated CSV.

### Excel cohort factors from persistence inputs

In modern Excel use B2:B4 = 65%, 35%, 60%. A8:A31 holds calendar cohort years 1–24. Paste into B8 and fill through B10, then use =B10*$B$4 in B11 and fill down. Keep full precision. Use positive persistence inputs with B3 ≤ B2 ≤ 1 and B4 < 1.

```excel
=LET(steps,1200,age,(SEQUENCE(3*steps)-0.5)/steps,surv,IF(age<0.25,$B$2^(4*age),IF(age<1,$B$2*($B$3/$B$2)^((age-0.25)/0.75),$B$3*$B$4^(age-1))),weight,1-ABS(age-(A8-1)),SUMPRODUCT(surv,IF(weight>0,weight,0))/steps)
```

Age is elapsed years since initiation. Under uniform starts, the fraction of initiation dates putting that age in calendar cohort year j is max(0,1−abs(age−(j−1))). Multiply by survival and integrate with midpoint steps. 1,200 steps per year controls numerical precision only. At month 3, weights are 75% and 25% in years 1 and 2. At month 18 they are 50% in each of years 2 and 3. Verified factors 32.98194%, 38.54149%, 21.46064%. Expected months =12*(B8+B9+B10/(1-$B$4)) ≈ 15.021. This is a model of paid exposure, not end-of-year persistence.

### Origin of the discontinuation shape

[Farmer AAN 2026 safety summary](https://praxismedicines.com/wp-content/uploads/2026/08/Farmer_AAN2026_E3-Study-2_Plenary.pdf#page=14) dates most adverse events to titration, not necessarily the discontinuations. No monthly Ulixa persistence curve was fitted. Trial attrition is a proxy at 12 weeks. The 35% one-year and 60% subsequent inputs were selected to approximate the existing 15-month duration. Piecewise exponential interpolation imposes monthly conditional exits of 13.38%, 6.65% and 4.17%. Treat 15.02 months as a calibration check only.

### Revised Excel cohort schedule | 26 December 2026

Supersedes the prior retention formulas for the user's spreadsheet. AG4:AG7 = 65% at month 3, 35% at month 12, 60% conditional retention over months 12–24, 80% each year after month 24. User assumption, not measured persistence. Row 4 paid starts are in persons. The separate constant-hazard CSV remains historical.

AG9 through AG12, fill down from AG9:

```excel
=LET(steps,1200,age,(SEQUENCE(4*steps)-0.5)/steps,surv,IF(age<=0.25,$AG$4^(4*age),IF(age<=1,$AG$4*($AG$5/$AG$4)^((age-0.25)/0.75),IF(age<=2,$AG$5*$AG$6^(age-1),$AG$5*$AG$6*$AG$7^(age-2)))),weight,1-ABS(age-(ROWS($AG$9:AG9)-1)),SUMPRODUCT(surv,IF(weight>0,weight,0))/steps)
```

AG13 =AG12*$AG$7 through AG32. First four annual factors are 32.98194%, 38.54149%, 22.30237%, 16.86983%. Lifetime months =12*(SUM(AG9:AG11)+AG12/(1-AG7)) = 21.38. In AJ5:BG28 reference factors $AG$9:$AG$32 and paid starts $AJ$4:$BG$4. Sum each column in row 29. Using 9,574 starts the 2027 cohort contributes 3,158, 3,690, 2,135 and 1,615 in its first four calendar years.
