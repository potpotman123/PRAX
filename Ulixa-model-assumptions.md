# Ulixacaltamide in US essential tremor | Model assumptions

[US launch WAC evidence and comparable drug prices](Ulixa-launch-WAC.md) · 26 December 2026 · $75,000 annual list price assumption, conditional on launch.

**[Current Ulixa adoption model and treatment-history weights](Ulixa-adoption.md)** · [2027–2050 Excel rows](Ulixa-Excel-rows.csv) · Supersedes earlier US adoption assumptions.

25 December 2026 · Working case conditional on approval · [Pitch](PRAX-pitch.md) · [Earlier valuation scenarios](Valuation.md) · [Clinical review](Clinical.md)

**What drives the forecast?** The model estimates how many people start, switch or add an ET drug each year, then applies the branded Ulixa share of each group. Market activity can grow even if the annual probabilities stay flat. Revenue depends on how many months those starts generate paid prescriptions.

## Patient funnel

The December 25 working sheet supplies these inputs. All patient counts are in thousands (k). Use full precision and round only for display.

| Input | Current case | Basis and interpretation |
|---|---:|---|
| US population | 342,471k in 2026 | Grow 0.80% compounded annually. A simple projection without age bands. |
| ET prevalence | 2.60% | Applied to total population. This is an input. Check age coverage before quoting an adult prevalence study. |
| Diagnosis | 20.00% in 2026 | Add 0.25 percentage points per year through 2050, reaching 26%. Modest improvement in recognition is assumed. No observed trend was used. |
| Currently treated | 65% of diagnosed | Working estimate allowing for treatment interruptions and prescriptions for other conditions. |
| Inadequately controlled or intolerant | 40% of treated | Includes treated patients who cannot tolerate their regimen. Uncertain clinical split. |
| Adequately controlled | 60% of treated | Residual group at the beginning of the year. |
| Currently untreated | 35% of diagnosed | Includes never treated and previously treated patients who stopped. Count each person once. |

**Check against US claims.** [Lin et al., 2025, Results and §3.2](https://pmc.ncbi.nlm.nih.gov/articles/PMC12551629/) estimated 0.42% age-standardized diagnosed prevalence among adults, about 1.1 million US adults in 2024. Of 19,511 eligible diagnosed adults, 73.8% had a possible ET treatment claim. A claim cannot establish current sustained use. The model implies 1.78 million diagnosed in 2026 (2.6% × 20% = 0.52% of all residents). Reconcile this higher figure before publication. Lin does not independently establish the model's prevalence or diagnosis fraction. Test a smaller diagnosed pool.

## Annual treatment decisions and brand share

| Starting segment | Annual decision rate, low / base / high | Mature Ulixa share | Base annual brand starts per 100 people |
|---|---:|---:|---:|
| Inadequately controlled or intolerant | 20% / 30% / 40% | 15% | 4.50 |
| Adequately controlled | 0% / 2% / 5% | 5% | 0.10 |
| Untreated | 5% / 10% / 15% | 5% | 0.50 |

These are scenario inputs. Count at most one qualifying decision per person per year. Exclude routine refills and dose adjustments. In 2026, treatment decisions still occur but Ulixa share is zero. Hold decision rates flat through 2050. All three groups already grow with population and diagnosis.

### Inadequate control | 30%

[Saifee et al., UK, treatment outcomes](https://doi.org/10.1159/000553098) report that 35.92% of 5,701 treated patients switched within 12 months and 49.90% within 24 months. [Becktepe et al., Germany, §3.3.3](https://www.frontiersin.org/journals/neurology/articles/10.3389/fneur.2025.1580919/full) report 46.1% and 61.0% in AOK, 40.9% and 53.7% in GWQ. Applying `1 − (1 − two-year share)^(1/2)` gives 29.2%, 37.6% and 32.0% respectively. The base takes the lower end. These cohorts began with newly treated patients across control levels. Applying them to established US patients with inadequate control is an extrapolation. Algorithms can also classify add-ons as switches.

[Williams et al., MDS 2024, abstract 1558](https://www.mdsabstracts.org/abstract/characteristics-and-treatment-patterns-of-patients-newly-diagnosed-with-essential-tremor-a-retrospective-claims-database-analysis-in-the-us/) found 37% of 14,425 treated US patients received one line, 14% two and 49% three or more. Median follow-up for treatment was 841 days and median first line lasted 166 days. The 63% reaching another line is cumulative.

### Adequate control | 2% with limited evidence

[Koller and Vetere-Overfield, 1989](https://pubmed.ncbi.nlm.nih.gov/2586774/) followed 50 ET patients through 12 months. Tolerance to the drug effect occurred in 12.5% on propranolol and 13.0% on primidone. [Calzetti et al., 1990](https://pubmed.ncbi.nlm.nih.gov/2375239/) followed 18 patients and documented dose escalation to maintain control. [Sasso et al., 1990](https://pubmed.ncbi.nlm.nih.gov/2306749/) reported three sedation-related discontinuations among 11 initial responders. None measures the desired annual switching rate among controlled patients.

Use 12.75% as a rough proxy for losing benefit. Assume this occurs halfway through the year and apply half a year of the 30% annual switch probability. Excel formula =12.75%*(1-(1-30%)^0.5) gives 2.08%, rounded to 2%. This assumes a constant switching hazard after loss of benefit. Other reasons for switching remain possible. Keep a patient who loses control in the original segment for this year's calculation to avoid counting the same decision twice.

[US Adelphi survey, ISPOR 2024, CO105](https://www.ispor.org/heor-resources/presentations-database/presentation/intl2024-3897/137833) found insufficient efficacy in 85% and tolerability concerns in 42% of 140 documented first-line stops. Reasons overlap. [The poster](https://www.ispor.org/docs/default-source/intl2024/finalispor-2024-adelphi-data-pos137833-pdf.pdf) reports 86% and 42% among 139. These are reasons among people who stopped, so they cannot establish the likelihood of a switch in someone doing well.

### Untreated | 10%

For people still without a first recorded treatment one year after diagnosis, estimate the annual probability of starting over the following four years. Read the share still untreated, S, from each Kaplan–Meier curve and compute 1 − (S60 / S12)^(1/4).

| Cohort | Initial N | S12 | S60 | Implied annual rate |
|---|---:|---:|---:|---:|
| [Germany AOK, Fig. 2](https://www.frontiersin.org/journals/neurology/articles/10.3389/fneur.2025.1580919/pdf#page=8) | 4,658 | 33.5% | 25.0% | 7.1% |
| [Germany GWQ, Fig. 2](https://www.frontiersin.org/journals/neurology/articles/10.3389/fneur.2025.1580919/pdf#page=8) | 5,538 | 47.0% | 36.8% | 5.9% |
| [UK CPRD, Fig. 2a](https://karger.com/ned/article-pdf/doi/10.1159/000553098/4560302/000553098.pdf#page=11) | 6,624 | 23.0% | 12.5% | 14.1% |

These are approximate readings. The unweighted mean is about 9%. We use 10% as a rounded scenario. UK counts at 24 months and after 48 months sum to more than the reported ever-treated total, so rely on the curve for this estimate. Broad drug definitions, geography and restarts limit transfer to the US. [Antonazzo et al.](https://pubmed.ncbi.nlm.nih.gov/37738526/) distinguish interrupted therapy from never starting. Separate them if restart data become available.

## How much of the market can Ulixa win?

[Pimavanserin Medicare study, supplement Table S-3, before matching](https://doi.org/10.1007/s40264-025-01543-8) gives shares of 8.2%, 14.2%, 12.7%, 16.7%, 14.1% and 14.7% in 2016–21 among 32,426 new atypical antipsychotic users with Parkinson’s psychosis. [Pham Nguyen et al., Optum](https://pmc.ncbi.nlm.nih.gov/articles/PMC11979419/) find 77 per 1,000 in 2016 and 175 per 1,000 in 2022 in Parkinson’s disease. These are branded CNS prescribing analogues in an older population with generic alternatives. The indication and decision differ from ET switches. Use 15% mature capture in high need and stress 10–25%. Lower assumed demand and generic-first access support testing 5% for each other segment. Neither 5% figure was measured in ET. Test zero for both.

**Launch.** Assume early 2027 approval and a full first selling year for simplicity. Multiply each mature share by 25%, 60%, 80%, 90%, 95% and 100% in years 1–6. Hold at 100% through 2040. This models physician adoption and coverage expansion. The resulting treated volume accumulates more slowly as patients refill.

| Ingrezza comparison | Total prescriptions | Share of year 6 |
|---|---:|---:|
| [2017](https://www.sec.gov/Archives/edgar/data/914475/000119312518042549/d446694dex991.htm) | 14,900 | 5.7% |
| [2018](https://www.sec.gov/Archives/edgar/data/914475/000156459019001996/nbix-ex991_6.htm) | 71,500 | 27.2% |
| [2019](https://www.sec.gov/Archives/edgar/data/914475/000091447521000004/nbix-20210108exhibit991.htm) | 132,700 | 50.5% |
| [2020](https://www.sec.gov/Archives/edgar/data/914475/000091447521000004/nbix-20210108exhibit991.htm) | 175,700 | 66.8% |
| [2021](https://www.sec.gov/Archives/edgar/data/914475/000091447522000009/nbix-20211231exhibit991.htm) | 200,000 | 76.1% |
| [2022](https://www.sec.gov/Archives/edgar/data/914475/000091447523000032/nbix-20230405.htm) | 262,900 | 100% |

Ingrezza launched in May 2017. These totals include refills. The earlier Ulixa cohort model produced 7.6%, 26.7%, 50.1%, 71.0%, 87.4% and 100% of year-six paid volume. Year five was faster than Ingrezza. Year six is a normalization point, with no implication that sales peak then.

**Generic competition.** The working case assumes January 2041 generic entry including the assumed Hatch–Waxman patent term extension. The actual extension, enforceability and entry date remain unverified. Apply 20%, 10%, 7.5% and 5% of mature branded share in 2041, 2042, 2043 and 2044–50 respectively. These are annual assumptions. [HHS ASPE, p. 4](https://aspe.hhs.gov/system/files/pdf/139331/ib_GenericMarket.pdf#page=4) cites historical brand volume retention of 14% at 12 months in 2007. Total prescription retention at a point in time differs from full-year new-start share. Model generic substitution on existing refills separately. Avoid applying the same shock twice.

## Annual acquisition schedule

All volumes in thousands. Let t = year − 2026. Diagnosed = 342471 × 1.008^t × 2.6% × (20% + 0.25% × t). Inadequate, adequate and untreated decision volumes are diagnosed × 26% × 30%, diagnosed × 39% × 2%, and diagnosed × 35% × 10%. The factor multiplies mature share, so branded starts = factor × SUMPRODUCT(segment decision volumes, mature shares). Calculate before rounding.

| Year | Diagnosed | Inadequate | Adequate | Untreated | All decisions | Factor | Gross Ulixa starts |
|---|---:|---:|---:|---:|---:|---:|---:|
| 2027 | 1817.5 | 141.8 | 14.2 | 63.6 | 219.6 | 25% | 6.29 |
| 2028 | 1854.7 | 144.7 | 14.5 | 64.9 | 224.0 | 60% | 15.40 |
| 2029 | 1892.3 | 147.6 | 14.8 | 66.2 | 228.6 | 80% | 20.95 |
| 2030 | 1930.5 | 150.6 | 15.1 | 67.6 | 233.2 | 90% | 24.05 |
| 2031 | 1969.1 | 153.6 | 15.4 | 68.9 | 237.9 | 95% | 25.89 |
| 2032 | 2008.2 | 156.6 | 15.7 | 70.3 | 242.6 | 100% | 27.79 |
| 2033 | 2047.8 | 159.7 | 16.0 | 71.7 | 247.4 | 100% | 28.34 |
| 2034 | 2087.9 | 162.9 | 16.3 | 73.1 | 252.2 | 100% | 28.90 |
| 2035 | 2128.5 | 166.0 | 16.6 | 74.5 | 257.1 | 100% | 29.46 |
| 2036 | 2169.6 | 169.2 | 16.9 | 75.9 | 262.1 | 100% | 30.03 |
| 2037 | 2211.3 | 172.5 | 17.2 | 77.4 | 267.1 | 100% | 30.60 |
| 2038 | 2253.5 | 175.8 | 17.6 | 78.9 | 272.2 | 100% | 31.19 |
| 2039 | 2296.2 | 179.1 | 17.9 | 80.4 | 277.4 | 100% | 31.78 |
| 2040 | 2339.4 | 182.5 | 18.2 | 81.9 | 282.6 | 100% | 32.38 |
| 2041 | 2383.2 | 185.9 | 18.6 | 83.4 | 287.9 | 20% | 6.60 |
| 2042 | 2427.6 | 189.4 | 18.9 | 85.0 | 293.3 | 10% | 3.36 |
| 2043 | 2472.5 | 192.9 | 19.3 | 86.5 | 298.7 | 7.5% | 2.57 |
| 2044 | 2518.0 | 196.4 | 19.6 | 88.1 | 304.2 | 5% | 1.74 |
| 2045 | 2564.0 | 200.0 | 20.0 | 89.7 | 309.7 | 5% | 1.77 |
| 2046 | 2610.6 | 203.6 | 20.4 | 91.4 | 315.4 | 5% | 1.81 |
| 2047 | 2657.8 | 207.3 | 20.7 | 93.0 | 321.1 | 5% | 1.84 |
| 2048 | 2705.6 | 211.0 | 21.1 | 94.7 | 326.8 | 5% | 1.87 |
| 2049 | 2754.0 | 214.8 | 21.5 | 96.4 | 332.7 | 5% | 1.91 |
| 2050 | 2803.0 | 218.6 | 21.9 | 98.1 | 338.6 | 5% | 1.94 |

**Excel checks.** In 2027 the effective brand shares are 3.75%, 1.25% and 1.25%. At maturity they are 15%, 5% and 5%. The blended mature share is about 11.46% of market decisions. In 2041 the three shares fall to 3%, 1% and 1%. The 2027 total of 219.56k differs from 219.7k obtained by rounding the starting pools first.

**Counting rule.** These are gross opportunities under a fixed annual segment mix. They can include repeat users across years. Before projecting first-ever starts, exclude prior initiators still represented in each pool. Track restarts separately if allowed. The earlier simplified cohort case removed all cumulative initiators from their original group forever, with no restarts, migration or explicit mortality. Do not subtract the same patients from the whole ET treatment market. If shares already reflect paid fills, use no additional approval or abandonment haircut on those fills. For written prescriptions, model paid conversion separately.

## From starts to net sales

| Provisional input | Working value | Evidence and limit |
|---|---:|---|
| Month 3 persistence | 65% | [Essential3 Study 1, safety table](https://www.sec.gov/Archives/edgar/data/1689548/000168954825000100/prax-20251016.htm) reports 35.6% study discontinuation and 27.0% discontinuation due to drug-related adverse events. These overlap. Trial participation is a rough proxy for commercial persistence. |
| Month 12 persistence | 40% | [Adamas 2020 10-K](https://www.sec.gov/Archives/edgar/data/1328143/000132814321000019/adms-20201231.htm) reports 45–50% for Gocovri. The lower Ulixa assumption reflects early attrition risk. |
| Subsequent annual retention | 70% | Conditional on remaining on treatment, a judgment about longer-term responders. |
| Refill coverage | 90% | First paid month counts in full. Apply to remaining on-treatment months only. Validate against fill data to avoid double-counting gaps. |
| Annual list price and gross-to-net | $75,000 and 50% | Illustrative flat price and deductions pending payer evidence. Annual net = $37,500. Test $50,000 net separately. |

For a paid start, interpolate persistence geometrically from 100% at month 0 to 65% at month 3 and 40% at month 12. Afterward use 40% × 70%^((month − 12)/12). With uniform monthly starts the first three calendar years contribute 4.545, 5.172 and 3.396 on-treatment months per start before missed refills. Multiply each subsequent year by 70%. Recompute these coefficients if persistence changes. Paid patient-years = (first paid starts + 90% × (on-treatment months − first paid starts)) / 12. US net sales in $m = paid patient-years in k × annual net dollars / 1,000.

[Praxis Investor Day, slides 40 and 47–48](https://www.sec.gov/Archives/edgar/data/1689548/000168954826000091/praxis_investorxdayx2026.htm) illustrates 2 million treatment seekers × 1% × $50,000 = $1 billion. The 10% analyst penetration and 36% physician intent examples imply $10B and $36B at that price. Intent, annual starts, peak patients and paid patient-years are different measures. At $37,500 net, $1B requires 26,667 paid patient-years.

## Version history and valuation boundaries

- The early core-only workbook used 2% prevalence, 35% inadequate control, 2040 generic entry and forecasts through 2039. The lower, base and higher mature acquisition rates were 2%, 4.5% and 8.75% (20% × 10%, 30% × 15%, 35% × 25%). Those runs gave peak US sales of $386M, $730M and $1.17B. The old base peaked at 13,581 first starts in 2032, 5.16% paid penetration of the core in 2035 and 19,455 paid patient-years in 2037. At $50k net that volume implied $973M. Adding 0.25% annual controlled and 0.50% untreated acquisition gave $988M at $37,500. These are historical checks only.
- The revised funnel uses 2.6% prevalence, 40% inadequate control, all three segments and 2041 generic entry. The initial 5% annual switch rate for controlled patients implied 6.55k gross starts in 2027 and 33.75k in 2040. The tolerance analysis lowered this rate to 2%, leaving the brand’s 5% share of those decisions unchanged. Updated gross starts are 6.29k and 32.38k. Refresh the cohort forecast before quoting peak sales for this version.
- [Valuation history](Valuation.md) preserves the prescriber-based approach, $45k net, 18 months, 45% cash margin, 12% discount rate, $2.5B other-asset placeholder and illustrative regulatory trees. The [pitch](PRAX-pitch.md) uses those earlier assumptions. The 60% long-term failure and 70% failure hypotheses remain exploratory. Keep approval risk separate from conditional sales and avoid weighting twice.
- The US schedule ends in 2050. No post-2050 value is included here. Check residual cash flows before assuming zero in a DCF. International economics, price erosion, payer conversion, costs, dilution and separate relutrigine and elsunersen valuations remain open. [Regulatory evidence](Regulatory.md) and [clinical evidence](Clinical.md) provide context.
