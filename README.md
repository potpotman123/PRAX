# PRAX research checkpoint | December 27, 2026

**[Sum-of-the-parts valuation summary](SOTP/Valuation-Summary.md)** · 28 December 2026 · [Corporate build](Corporate/Corporate-Build.md) · [Reproduce](SOTP/valuation_validation.py) · $128.38 a share on the inputs now in the workbook; see the note on which Ulixa case that reflects.

**[Relutrigine and elsunersen diligence and rNPV](Other-Pipeline/Assumption-Summary.md)** · 28 December 2026 · [Reproduce](Other-Pipeline/rnpv_validation.py) · Combined risk-adjusted value $1.44B at 45% and 55% approval. Vormatrigine not valued.

**[Start here for the latest Ulixa ET model](Ulixa-current.md)** · [Reproduce patient cohorts and rNPV](ulixa_snapshot.py) · 40% approval, 10.56% WACC.

[US launch WAC evidence and comparable drug prices](Ulixa-launch-WAC.md) · 26 December 2026 · $75,000 annual list price assumption, conditional on launch.

**[Ulixa adoption history and treatment-history weights](Ulixa-adoption.md)** · [2027–2050 Excel rows](Ulixa-Excel-rows.csv) · Historical CSV uses the prior retention method.

**[Read the editable two-page PRAX short pitch](PRAX-pitch.md)** · December 23, 2026

**Working question.** Can ulixacaltamide sustain enough paying patients to justify the valuation even if FDA approves it for essential tremor? The initial short thesis focused on rejection. Early patient responses, Day 56 robustness checks and later regulatory disclosures weakened that argument. A real symptomatic effect, disappointing persistence and a poor return for a short seller on approval can all coexist.

## Evidence and changes of view

1. [Phase 2a individual plots, figures 11–12](https://praxismedicines.gcs-web.com/static-files/979403c5-43c1-4da5-b191-3d3c48bf9190#page=30) show some large responses. This was an interim open-label display. In the [later randomized withdrawal](https://www.sec.gov/Archives/edgar/data/1689548/000168954822000037/a944-221partbtopline_irs.htm), six continued and five switched to placebo. Functional worsening favored continued drug, nominal p<0.05. Kinesia ONE separation was inconclusive. Small selected samples cannot establish population response rates.
2. [Essential1 slides 15–18](https://www.sec.gov/Archives/edgar/data/1689548/000168954823000062/praxisapril2023corporate.htm) and [patient waterfall plots](https://www.sec.gov/Archives/edgar/data/1689548/000168954823000062/praxisapril2023corporate016.jpg). Phase 2b missed its 13-item primary endpoint (−3.01 vs −1.44, p=0.126). Excluding performance items yielded nominal p=0.042 and TETRAS ADL p=0.026. The 78 vs 38 mITT split and missing visits complicate visual comparisons. No clear 60 vs 100 mg dose separation. [Culper pp. 5–6](https://culperresearch.com/wp-content/uploads/2025/11/Culper_PRAX_11-20-2025.pdf#page=5) emphasizes this trial. The secondary results justify further testing. A distinct responder subgroup remains unproven.
3. [Essential3 registry history](https://clinicaltrials.gov/study/NCT06087276?tab=history). Audit the move from Day 84 to Day 56 following the futility recommendation. Determine who was blinded and when changes were decided, submitted and posted. Study 1 randomized 236 vs 237, mITT 199 vs 233. Reported discontinuation was 35.6% vs 5.6%. Stopping treatment, missing a visit and exclusion from analysis are different events. Study 2 randomized 80 responders after exposure and addresses maintenance among selected responders.
4. [Day 56 ITT sensitivity results, slide 35](https://www.sec.gov/Archives/edgar/data/1689548/000168954826000091/praxis_investorxdayx2026.htm). Benefit was 2.57 points with repeated measures, 2.59 with multiple imputation, 2.12 under placebo-based imputation and 1.41 under return to baseline. A 2.5-point penalty yielded 1.77 (p=0.0009), 4.5 yielded 1.15 (p=0.0346), and 5 yielded 0.99 (p=0.0696). Culper predicted loss of significance at five points. Clinical plausibility depends on missing patients’ predicted outcomes. The ratio to the average treatment effect does not settle it.
5. The observed contrast narrowed from 2.6 at Week 8 to 1.5 at Week 12. Obtain equivalent Day 84 sensitivity analyses before inferring waning. Compare responder rates using 3 points, the sponsor's 1.25 estimate and the [independent 4.1 patient anchor](https://pubmed.ncbi.nlm.nih.gov/42742622/). Within-person thresholds cannot directly classify group differences. Functional mADL11 scores cannot be converted to percent tremor amplitude reduction. [Propranolol and primidone](https://pubmed.ncbi.nlm.nih.gov/3514797/) have small historical accelerometry studies. No head-to-head Ulixa advantage established.

## FDA and other assets

The [FDA review timetable](https://www.fda.gov/media/151712/download#page=9) separates filing completeness from scientific sufficiency. Breakthrough designation expedites development. [FDA procedures](https://www.fda.gov/media/72710/download#page=4) allow major deficiencies to preclude labeling or postmarketing talks. [Mid-cycle](https://www.sec.gov/Archives/edgar/data/1689548/000168954826000082/praxisq22026pr.htm) disclosed no major efficacy or safety issues to date. [November 10-Q p. 23](https://investor.praxismedicines.com/static-files/b0642a61-fd7e-4d90-a594-4b7941dd6db3#page=23) described labeling as central to late-cycle discussion. [December 21 8-K](https://www.sec.gov/Archives/edgar/data/1689548/000168954826000101/prax-20261221.htm) reported completed postmarketing requirement and commitment negotiations. Completion of labeling negotiations remains unverified. These correlated sponsor reports are encouraging. No calibrated probability follows. Target action January 29, 2027.

[Relutrigine CRL](https://download.open.fda.gov/crl/CRL_NDA221226_20261214.pdf) and [meeting excerpts and sponsor rebuttal](https://www.sec.gov/Archives/edgar/data/1689548/000168954826000101/exhibit991.htm) concern a separate epilepsy application. Sixteen weeks of immediate vs delayed treatment dilutes exposure contrast. Pooling active periods against four weeks of placebo risks time and repeated-measure bias. Seek the concurrent Weeks 1–4 seizure estimate and uncertainty. Check SAP versions, interim error control and data access. Do not assume agreement on design settled the analysis. Value relutrigine and elsunersen separately.

## Commercial and valuation tests

The December 21 reference was $339.62. At steady state 19,000 targeted clinicians × 50% active × four annual paid starts × 18/12 paid years = 57,000 active patients. At $45,000 net annually this gives $2.565B mature sales. The draft reverse valuation needs about 86,182 patients or $3.88B under the same assumptions. Reconcile 45% cash margin, 12% discount rate, $2.5B other pipeline value, cash, burn and dilution. Approval-only slow/base/strong examples were $105/$262/$567. These are illustrative model outputs.

The 60% no-foreseeable-approval hypothesis is a stress test. With 20% weak ($0.5B peak), 15% moderate ($2.5B), 5% strong ($7B), weighted peak sales equal $825M. Define a horizon and model delayed approvals separately. First-cycle rejection does not imply permanent failure. Test high approval probabilities too.

## Priorities for the next update

- Obtain protocols, SAP revisions, observed post-discontinuation visits, deidentified ADSL, QS, DS, AE, EX and efficacy analysis files. No public Phase 3 patient dataset located. Distinguish digitized plots from original records.
- Test adverse-event unblinding, baseline severity, Day 84 robustness and responder distributions. Preserve competing explanations.
- Match FDA precedents at the same review stage including failures. Separate completed negotiations from discussions.
- Independently reconstruct payer access, gross-to-net deductions, step therapy, paid conversion, refills and duration. Track paid patient-months across four to eight quarters. Durable benefit and high persistence would weaken the short. Check borrow cost and approval-gap risk before any trade.
