# PRAX short report — figure map and build guide

**2 January 2027** · This plan supersedes the [earlier lineup](https://github.com/potpotman123/PRAX/blob/dd788d417ddfaad7caa15c4ee832805ace78e17f/Exhibits.md). Combine the Phase 2 and Phase 3 performance evidence in Figure 2. Give the revenue projection model (RPM) and sum-of-the-parts valuation (SOTP) separate slots. Omit reverse valuation.

| Figure | Working title | Placement | Format |
|---|---|---|---|
| 1 | [Wall Street Has Already Declared Victory](#figure-1) | Setup | Stock chart and eight analyst estimates |
| 2 | [When Placebo Wins, Change the Endpoint](#figure-2) | Thesis 1 | Patent excerpt and two evidence tables |
| 3 | [“We Know What Was Happening at Week Eight”](#figure-3) | Thesis 1 | TD Cowen excerpt and arithmetic reconstruction |
| 4 | [Four Weeks Later, 42% Less Treatment Separation](#figure-4) | Thesis 1 | Study 1 trajectory and amendment timeline |
| 5 | [The Curious Case of the Vanishing Patients](#figure-5) | Thesis 2 | Patient disposition and adverse events |
| 6 | [Unwinding Management’s Methodological Decisions](#figure-6) | Thesis 2 | Two scenario waterfalls |
| 7 | [How Good Is Ulixa, Actually?](#figure-7) | Thesis 3 | First-line comparisons using two denominators |
| 8 | [We’ve Seen This Movie Before](#figure-8) | Additional considerations | Highlighted FDA letter |
| 9 | [Getting Patients Onto Ulixa Is Only Half the Battle](#figure-9) | Valuation | Patient funnel and annual revenue forecast |
| 10 | [Even $5 Billion in Peak Sales Isn't Enough](#figure-10) | Valuation | Standalone sum-of-the-parts valuation |

**Production status.** Figure 1 is rendered with broker verification pending. Figure 7 is rendered and was previously numbered 5. The other eight are specifications. Use the figure numbers above for all report references and filenames.

**Style.** White background, charcoal text, slate comparisons and burgundy #790D23 for emphasis. Highlight original documents in pale yellow. Preserve the speaker, date and surrounding language in crops. Label any emphasis added. Use dashed outlines or hatching for estimates and solid marks for reported data. Keep source, visit and analysis population visible at final print size. Save editable SVG, high-resolution PNG and underlying CSV where applicable, following the Exhibit-07 naming convention.

<a id="figure-1"></a>

## 1. Wall Street Has Already Declared Victory

[Figure 1 PNG](Exhibit-01.png) · [Editable SVG](Exhibit-01.svg) · [Prices](Exhibit-01-prices.csv) · [Broker inputs](Exhibit-01-brokers.csv) · [Generator](figure_01.py)

![PRAX share price and approval estimates](Exhibit-01.png)

Run `python3 figure_01.py` with PyMuPDF. Prices use [Digrin](https://www.digrin.com/stocks/detail/PRAX/price) monthly closes dated to the last trading day through June 2025 and [ChartExchange](https://chartexchange.com/symbol/nasdaq-prax/historical/) daily closes from July 15, 2025. The price markers track market sessions (Feb 28, Dec 5, Jun 2 and Dec 16) and may follow the news date. The future FDA target is displayed below the plot. The eight estimates come from the research notes below. They have not been independently verified against complete reports.

**After the investment setup.** Give two-thirds of the width to a simplified [stock chart](PRAX-catalysts.png). Update it through the December 31 close. Mark February 2025 futility, October 2025 Essential3 results, December 2025 EMBOLD, June 2026 POWER1, December 2026 relutrigine CRL and the January 2027 PDUFA target as a future event. Highlight $57.35 to $189.99 over October 16–17, 2025, or +231%. Use the [original broker bars](https://github.com/potpotman123/PRAX/blob/9da79f1c83aa525d6ae1c17133763859d105b92b/Exhibit-01.svg) on the right with a common 0–100% axis and a contrasting 40% model estimate.

**Caption.** Two sessions around the Essential3 readout accounted for 43.9% of the three-year dollar gain per share. The median approval estimate in our eight-report sample was 85%.

**Check.** ($189.99 − $57.35) / ($324.70 − $22.28). This measures event timing, without attributing every dollar to ulixa. [Monthly prices](https://www.digrin.com/stocks/detail/PRAX/price) · [October prices](https://www.financecharts.com/stocks/PRAX/value/pe-ratio-averages). Verify the broker inputs below before publication.

[Sell-side PoS and sales table for Figure 1](Exhibit-01-sell-side.csv) · Blank cells indicate missing evidence. PoS values and sales figures use December 29 LSEG excerpt notes unless indicated. [William Blair](https://www.williamblair.com/News/Praxis-Precision-Medicines-Inc-Research-Initiation) describes roughly $10B of achievable global peak sales. [Guggenheim coverage](https://za.investing.com/news/analyst-ratings/guggenheim-raises-praxis-precision-medicines-stock-price-target-on-essential-tremor-opportunity-93CH-4106004) reports about $6B US peak in February 2026. Do not average sales across geographies or treat cited consensus as a proprietary estimate.
<details><summary>Broker inputs and provenance</summary>

| Broker | Note date in 2026 | Reported probability |
|---|---|---:|
| Piper Sandler | Dec 22 | 95% |
| JonesTrading | Nov 13 | 95% |
| H.C. Wainwright | Dec 22 | 90% |
| TD Cowen | Dec 20 | 85%+ |
| J.P. Morgan | Dec 8 | 85% |
| Jefferies | Nov 12 | 75–85% |
| Wells Fargo | Nov 16 | 75% |
| Wolfe Research | Nov 13 | 70% |
| Our model | Dec 27 | 40% |

**Source and publication check.** Broker figures come from Dec 29 research notes transcribing LSEG keyword excerpts, without retrieving paid report pages. Original report links were unavailable in the recovered notes. Confirm percentages, report dates and whether each refers to first-cycle or eventual ET approval before publication. Our assumption comes from the asset model. These are selected broker estimates, not a price-implied probability or a formal consensus. For summary statistics only, use 85% for TD Cowen and 80% for Jefferies. Median 85%, arithmetic mean 84.375%. The chart retains the qualifiers.

**Commercial context for the opening paragraph.** The same excerpt notes record William Blair at $10.04B worldwide and $7.9B US (Dec 7), J.P. Morgan at $9B US (Dec 8), Wolfe at $5B US (Nov 13), TD Cowen at $6.2B by 2034 (Dec 15) and Jefferies at $3–3.5B+ (Nov 12). Needham cited roughly $10B as consensus (Dec 18). Verify geography, year and risk weighting before comparing. Do not average these figures or attribute the consensus reference to Needham as its own forecast.

</details>

<a id="figure-2"></a>

## 2. When Placebo Wins, Change the Endpoint

**After the Phase 2 endpoint discussion.** Crop the [patent, pp. 47–48](https://patentimages.storage.googleapis.com/3a/ad/b8/461a1a6c6f2cd8/WO2024182677A1.pdf#page=48) across the top. Highlight the sentence reporting less improvement than placebo on handwriting and bilateral spirals. Leave the task names in view. Below it place two small tables side by side.

| Essential1 at Day 56 | Benefit vs placebo | p |
|---|---:|---:|
| Prespecified mADL | 1.58 | .126 |
| Post hoc mADL11 | 1.82 | .042 nominal |

| Essential3 exploratory treatment classification | Week 8 | Week 12 |
|---|---:|---:|
| Nominally significant individual features | 4/13 | 0/13 |
| Candidate subsets | 377 | 377 |
| Best large-spiral AUC | .613 | .601 |
| Best small-spiral AUC | .646 | .620 |

**Caption.** Removing the tasks increased the estimated Phase 2 contrast by 0.24 points. The strongest Week 12 spiral model in Phase 3 achieved an AUC of 0.620 for distinguishing treatment assignment.

Use [patent Figure 15](https://patentimages.storage.googleapis.com/3a/ad/b8/461a1a6c6f2cd8/WO2024182677A1.pdf#page=89) and [AAN slides 9–12](https://praxismedicines.com/wp-content/uploads/2026/08/Petrou_AAN2026_Spirals.pdf#page=9). The 377 subsets include 13 singles, 78 pairs and 286 triplets. Keep the separate responder models out of this table. Weak classification alone cannot establish absence of treatment effect. Full poster and [methods](Clinical.md) go in the appendix.

<a id="figure-3"></a>

## 3. “We Know What Was Happening at Week Eight”

**At the Study 2 visibility discussion.** Use the [March 5, 2025 transcript](https://stockanalysis.com/stocks/prax/transcripts/324971-td-cowen-45th-annual-healthcare-conference/). Verify the headline against the transcript. Highlight Souza’s comments on Week 8, the small group at Praxis and the window into treatment effects. Preserve the question and attribution. Place the following calculation directly below.

| Week 8 mADL11 improvement | Illustration | Reported Study 1 |
|---|---:|---:|
| Placebo | 2 × 3.0 − 4.2 = 1.8 | 1.7 |
| Treatment separation | 4.2 − 1.8 = 2.4 | 2.6 |

**Caption.** Substituting the Study 2 lead-in mean for Study 1’s active mean approximates the final contrast within 0.2 points.

**Check before use.** Verify 4.2 refers to the relevant full lead-in group, rather than selected responders or pooled studies. Label 3.0 as the approximate midpoint of the final rounded arm estimates. This is a retrospective illustration assuming equal weights and comparable groups. It cannot establish what blinded aggregate data were available at the time, who accessed them or how management used them. [Study 2 presentation](https://praxismedicines.com/wp-content/uploads/2026/08/Farmer_AAN2026_E3-Study-2_Plenary.pdf) · [Study 1 filing](https://www.sec.gov/Archives/edgar/data/1689548/000168954825000100/prax-20251016.htm)

<a id="figure-4"></a>

## 4. Four Weeks Later, 42% Less Treatment Separation

**Close Thesis 1.** Use a thin timeline above the clinical plot. Mark [Feb 28 futility](https://www.globenewswire.com/news-release/2025/02/28/3034690/0/en/Praxis-Precision-Medicines-Provides-Update-on-Essential3-and-Corporate-Update.html), Mar 5 TD Cowen, Sep 24 registry submission, Oct 10 primary completion and Oct 16 results, all in 2025. Bracket the 16 days between submission and primary completion. Check [registry history](https://clinicaltrials.gov/study/NCT06087276?tab=history). A registry date alone cannot date the internal decision or unblinding.

Replot both arms by visit from the [Study 1 poster](https://praxismedicines.com/wp-content/uploads/2026/04/Souza_AAN2026_E3-Study-1.pdf). Show improvement as positive. Mark Day 56 and shade Days 77–84. Label the modeled 2.57-point gap and the later ≈1.50-point gap. Keep the late average separate from the Day 84 point.

**Caption.** Study 1’s mADL11 advantage was about 42% smaller at the original late assessment. Both contrasts favored ulixa (p < .0001 and p = .0049). These tests do not establish a statistically significant decline over time. [Filing and footnote](https://www.sec.gov/Archives/edgar/data/1689548/000168954825000100/prax-20251016.htm)

<a id="figure-5"></a>

## 5. The Curious Case of the Vanishing Patients

**Between functional unblinding and the mITT discussion.** Use aligned counts on the left and paired incidence bars on the right, always ulixa then placebo. Separate enrollment, analysis eligibility and visit observations visually. Patients can miss a visit and return.

| Study 1 | Ulixa | Placebo |
|---|---:|---:|
| Randomized | 236 | 237 |
| Dosed | 233 | 234 |
| mITT | 199 | 233 |
| Dosed but outside mITT | 34 | 1 |
| Day 56 scores | 160 | 229 |
| Day 84 scores | 150 | 221 |

| Selected symptoms | Ulixa | Placebo |
|---|---:|---:|
| Euphoric mood | 12.9% | 1.3% |
| Paraesthesia | 9.9% | 2.1% |
| Constipation | 24.5% | 6.8% |
| Brain fog | 11.6% | 3.4% |
| Dizziness | 24.0% | 11.5% |

**Caption strip.** Overall study discontinuation was 35.6% vs 5.6%. Drug-related adverse events led to discontinuation in 27.0% vs 1.7%. These imbalances raise a blinding question without measuring whether patients guessed treatment correctly.

[Visit counts, slide 14](https://investors.praxismedicines.com/static-files/b934d94c-9b8a-443d-af6c-71ecb8d1441e#page=14) · [Safety table](https://investors.praxismedicines.com/static-files/81c13da3-a1d6-4b3b-b37c-8eb716a78971#page=31) · [Population definitions](Ulixa-MCID.md)

<a id="figure-6"></a>

## 6. Unwinding Management’s Methodological Decisions

**Close Thesis 2.** Draw paired waterfalls with the same vertical axis. Show the two reported visits as solid columns and hatch both hypothetical steps. Label the final two p-values as conditional estimates.

| Benefit in points | Copy reference | Baseline carried forward |
|---|---:|---:|
| Reported Week 8 mADL11 | 2.57 | 2.57 |
| Reported late mADL11 | ≈1.50 | ≈1.50 |
| Transfer Week 8 imputation ratio | 1.24 | 0.82 |
| Add estimated Phase 2 task effect | 1.00 | 0.58 |
| Conditional p at fixed SE | ≈.106 | ≈.344 |

**Calculation.** Multiply 1.50 by 2.12/2.57 or 1.41/2.57, then subtract 0.2392. The late visit uses mITT, the Week 8 sensitivity ratios use ITT and the expanded scale comes from Phase 2. The last step changes the score itself.

**Caption.** Both central scenarios cross p = .05. The result depends on the transferred effects and standard error. Using the Day 42 task effect instead yields p ≈ .036 under copy reference. These scenarios cannot recover actual Phase 3 patient outcomes.

[Investor Day slide 35](https://www.sec.gov/Archives/edgar/data/1689548/000168954826000091/praxis_investorxdayx2026.htm) · [Reconstruction and alternate cases](https://github.com/potpotman123/PRAX/blob/cdc1e74e2cba53c963d5a10e66add42b74036804/Ulixa-performance.md)

<a id="figure-7"></a>

## 7. How Good Is Ulixa, Actually?

**At the historical comparison in Thesis 3.** Keep the existing two aligned panels. The left shows the net change divided by scale width. The right subtracts placebo improvement as a percentage of its baseline from active improvement as a percentage of its baseline. Leave CGI-S baseline unavailable.

![Functional score comparisons](Exhibit-07.png)

**Caption.** The older trials reported larger numerical gaps on different scales. Small samples, shorter durations and crossover designs limit direct comparison. The order of the two generics changes with the denominator.

[Source audit](Ulixa-first-line.md) · [SVG](Exhibit-07.svg) · [CSV](Exhibit-07.csv) · [Generator](ulixa_firstline.py). Regenerate with `python3 ulixa_firstline.py --png` using PyMuPDF.

<a id="figure-8"></a>

## 8. We’ve Seen This Movie Before

**After the relutrigine paragraph.** Crop [FDA CRL, page 2](https://download.open.fda.gov/crl/CRL_NDA221226_20261214.pdf#page=2) into two enlarged excerpts. Preserve NDA 221226, date and section headings. Highlight the alternative model’s fit, four of six DMC members being employees, absence of independent physicians or clinical scientists, SAP timing and the discrepancy between the plan and analysis. Use minimal annotation.

**Caption.** FDA comments on the relutrigine application, December 14, 2026. Emphasis added. Keep the product name prominent so readers do not mistake these findings for FDA conclusions about ulixa.

<a id="figure-9"></a>

## 9. Getting Patients Onto Ulixa Is Only Half the Battle

**At the RPM discussion.** Left panel follows diagnosed US patients through three segments (untreated, adequately controlled, inadequately controlled or intolerant), annual initiation or treatment change, physician capture, paid conversion and retained patient-years. Show launch and mature capture separately. Label the persistence assumptions at three and twelve months. Treat trial discontinuation as context for the assumptions.

Right panel stacks annual US and ex-US net revenue through 2050, conditional on approval. Mark launch, peak year and sales, and assumed loss of exclusivity. Sum patient-years by initiation cohort and multiply by annual net price, applying paid conversion and generic erosion once. Tie both geographies to the same workbook as Figure 10.

**Caption template.** Under the draft assumptions, annual worldwide net sales peak near $5B conditional on approval. Add the 2.79% penetration figure only after identifying its year, numerator, geography and denominator.

[Historical cohort assumptions](Ulixa-current.md) · [Pricing evidence](Ulixa-launch-WAC.md). Refresh from the final RPM before plotting.

<a id="figure-10"></a>

## 10. Even $5 Billion in Peak Sales Isn't Enough

**Immediately before the conclusion.** Use a full-width valuation table. Show USD millions except per-share figures. Keep the revenue curve in Figure 9.

| Row | Peak sales | Approval probability | Unrisked NPV | Risk-adjusted value | Per share |
|---|---|---|---|---|---|
| Ulixacaltamide | From Fig. 9 | 40% draft | From DCF | From DCF | Calculate |
| Relutrigine | From model | From model | From DCF | From DCF | Calculate |
| Elsunersen | From model | From model | From DCF | From DCF | Calculate |
| Corporate overhead and other adjustments | | | | Separate signed rows | Calculate |
| Enterprise value | | | | Subtotal | Calculate |
| Net financial assets and incremental tax assets | | | | Separate rows | Calculate |
| Equity value | | | | Total | Target |

Show fully diluted shares beneath the bridge. Highlight target, dated reference price and downside. Check tax assets and overhead enter once, prelaunch costs receive the intended weighting and the asset totals reconcile to equity. Explain the 40% judgment in the text.

**Draft caption pending reconciliation.** At approximately $5B in peak sales conditional on approval, the draft target of $189.84 implies 41.5% downside from the [December 31, 2026 close](https://stockanalysis.com/stocks/prax/history/) of $324.70.

**Model version warning.** The [December 28 SOTP snapshot](https://github.com/potpotman123/PRAX/blob/742c1098767edeed5f44ea6b4fbabaec3a0b478b/SOTP/Valuation-Summary.md) gives $128.38 using different commercial inputs. Use it for layout only. Reconcile the latest workbook before finalizing either valuation figure or its headline. This map changes no model assumptions.
