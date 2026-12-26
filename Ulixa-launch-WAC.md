# Ulixacaltamide | US launch WAC for essential tremor

26 December 2026 · Conditional on a 2027 launch · [Model assumptions](Ulixa-model-assumptions.md)

**Use $75,000 per full treatment year in the US.** This is an analyst estimate of the list price Praxis will choose. It equals $6,164 per 30 treatment days. The evidence does not establish that insurers will accept this price without access restrictions or substantial concessions.

## Basis for the estimate

- [Praxis, 12 November 2026 investor presentation, slides 46–47](https://www.sec.gov/Archives/edgar/data/1689548/000168954826000091/praxis_investorxdayx2026.htm) provides a planning range of $50,000–$100,000 annual wholesale acquisition cost (WAC). Its $50,000 patient-year example on slide 47 is **net**. The in-market comparator prices on slide 46 include increases after launch.
- [Investor Day transcript, commercial presentation](https://stockanalysis.com/stocks/prax/transcripts/784424-investor-day-2026/) illustrates $70,000–$80,000 WAC and $50,000 net with approximately 30–40% gross-to-net deductions. Management said the final price would be set at launch. The $75,000 midpoint is a signal of manufacturer intent. Both figures come from one company presentation, so count them once.
- Juvmo is the closest recent launch by date, once-daily oral dosing, adult movement-disorder prescribers and established oral alternatives. [AbbVie approval announcement](https://news.abbvie.com/2026-09-28-U-S-FDA-Approves-AbbVies-JUVMO-TM-tavapadon-for-Parkinsons-Disease) and [FDA label](https://www.accessdata.fda.gov/drugsatfda_docs/label/2026/220415Orig1s000lbl.pdf). [ICER](https://icer.org/wp-content/uploads/2026/11/ICER_Parkinsons-Disease_Final-Report_110326.pdf#page=79) reports $58,800 for the year, equal to 12 packs. The 365-day figure below includes five more days.
- The estimate implies a 25.8% premium to Juvmo. Ingrezza and Austedo show that a higher price is commercially possible in movement disorders, but their indications differ. The lower-priced Parkinson's adjuncts show how widely WAC varies. No clinical superiority premium over generic ET options was assumed. The price-setting evidence comes from management, with $60,000 as the closest single launch benchmark. No equally weighted peer average.
- Nuplazid illustrates the danger of using prevailing prices as launch prices. Praxis shows $5,120 per 30 days in 2026, versus $1,950 at launch. Using $62,293 as its 2016 launch WAC would overstate it by 2.63×.

## US launch comparisons

Amounts per full maintenance year. For 30-day packages multiply by 365/30. Preserve annual amounts when only annual pricing is disclosed. Exclude first-fill titration, free supply, discontinuation and rebates. The last column uses [BLS all-items CPI-U, US city average, unadjusted](https://www.bls.gov/regions/mid-atlantic/data/consumerpriceindexhistorical_us_table.htm) to put older launches in November 2026 dollars. Multiply the unrounded annual price by 336.040 divided by the reference-month index. This is a purchasing-power check, not a pharmaceutical inflation forecast.

| Drug and setting | Price reference month | WAC basis and source | Annual nominal | CPI-U | Nov 2026 dollars |
|---|---|---|---:|---:|---:|
| Juvmo, Parkinson's disease | Nov 2026 near launch | [AbbVie WAC p. 2](https://www.e-abbvie.com/Upload_Images/PriceList/Pharmaceutical%20Product%20Wholesaler%20Acquisition%20Cost%20Price%20List.pdf#page=2) $4,900 / 30 maintenance tablets, all strengths | $59,617 | 336.040 | $59,617 |
| Ingrezza 80 mg, tardive dyskinesia | Oct 2017 strength introduction | [Neurocrine 8-K](https://www.sec.gov/Archives/edgar/data/914475/000119312517303863/d467268d8k.htm) $6,225 / 30 capsules at [80 mg/day](https://www.accessdata.fda.gov/drugsatfda_docs/label/2017/209241lbl.pdf) | $75,738 | 246.663 | $103,181 |
| Austedo, Huntington's chorea | Apr 2017 | [BioCentury](https://realendpoints.com/wp-content/uploads/2018/01/BioCentury-4-15-17-WAC-a-mol.pdf#page=1) annual, [24 mg/day example](https://www.fiercepharma.com/pharma/hungry-for-specialty-sales-teva-undercuts-generics-new-huntington-s-med-austedo) | $60,000 | 244.524 | $82,456 |
| Gocovri, levodopa-related dyskinesia | Oct 2017 | [ND Medicaid p. 24](https://ndmedicaid.acentra.com/wp-content/uploads/sites/17/2024/03/All_Handouts_2018.pdf#page=24) $2,375 / 60 × 137 mg at two daily. [Adamas 10-K](https://www.sec.gov/Archives/edgar/data/1328143/000162828018002045/adms1231201710k.htm) gives $28,500 for 12 fills | $28,896 | 246.663 | $39,366 |
| Nuplazid, Parkinson's psychosis | May 2016 | [Acadia Q1 call](https://www.roic.ai/quote/ACAD/transcripts/2016-year/1-quarter) $1,950 / 30 days at 34 mg/day | $23,725 | 240.229 | $33,187 |
| Nourianz, Parkinson's OFF episodes | Oct 2019 | [Kyowa Kirin Q3 call p. 12](https://ir.kyowakirin.com/en/library/earnings/earnings0/main/07/teaserItems1/00/linkList/02/link/transcript_2019_q3_en.pdf#page=12) $50/day | $18,250 | 257.346 | $23,831 |
| Ongentys, Parkinson's OFF episodes | Sep 2020 | [Neurocrine 8-K](https://www.sec.gov/Archives/edgar/data/914475/000119312520191864/d904938d8k.htm) $590 / 30 capsules | $7,178 | 260.280 | $9,268 |
| Rezdiffra, MASH, included by Praxis despite different specialty | Mar 2024 | [Madrigal slide 27](https://ir.madrigalpharma.com/static-files/f3971a3b-c0ce-4db8-93e7-ac46afabb42a#page=27) annual | $47,400 | 312.332 | $50,998 |

Ingrezza originally launched as a [40 mg capsule at $5,275 per 30](https://www.sec.gov/Archives/edgar/data/914475/000119312517136695/d376977d8k.htm). The table uses the later launch of the recommended maintenance strength. Austedo's original orphan indication and dose are important limitations. The sources do not establish comparable payer coverage.

## Excel implementation

Enter 75000 in the first commercial year's annual WAC input. Annual net price = WAC × (1 − GTN deductions). At 33⅓% deductions the net is $50,000. The older placeholder of 50% deductions gives $37,500. That difference is a separate GTN decision. The 70% paid-start conversion already affects volume. Do not multiply the price by it. Apply annual net price to branded paid patient equivalents once. For millions of dollars divide by 1,000 if the volume is in thousands or 1,000,000 if in persons.

Update upon a formal US launch price, label and pack disclosure. No assumption about future price growth, coverage or approval is implied by this WAC estimate.

## Annual WAC growth | 26 December 2026

Use a nominal 2.5% annual increase in 2028–40, then flat brand WAC from assumed 2041 generic entry. An inflation-like modelling choice, with no automatic CPI adjustment. $75,000 × 1.025^13 = $103,388 in 2040. Apply generic displacement in branded volume only. Constant GTN implies equal growth in net price. Validate separately before relying on this for valuation.

[Drug Channels](https://www.drugchannels.net/2026/07/2025-gross-to-net-realities-at-eight.html) reports 3.7% average list growth but 1.8% average net decline for eight large manufacturers in 2025. [CMS Part D calculation](https://www.cms.gov/files/document/medicare-part-d-inflation-rebate-program-initial-guidance.pdf#page=5) compares an AMP-based measure against an inflation-adjusted benchmark. This creates a disincentive for above-inflation increases without directly capping WAC.

## Gross-to-net deduction | 26 December 2026

Use **35%** of branded gross sales as the provisional US deduction from launch. This replaces the unverified 50% placeholder. At $75,000 WAC, $26,250 of deductions leaves $48,750 per fully paid branded patient-year. Excel E42 = 35%, F42 =$E$42 and fill right. E43 =E40*(1-E42). The 70% paid conversion applies only to new starts. Model generic substitution in volume. Reassess the flat deduction when formulary terms or actual net sales emerge. It passes every percentage point of WAC growth into net price.

- [Praxis transcript](https://stockanalysis.com/stocks/prax/transcripts/784424-investor-day-2026/) illustrates 30–40%, not guidance. [Slide 54](https://www.sec.gov/Archives/edgar/data/1689548/000168954826000091/praxis_investorxdayx2026.htm) anticipates ~65% Medicare Part D, ~30% commercial and possible propranolol step therapy. No measured net discounts by channel.
- [Acadia FY25 call](https://www.fool.com/earnings/call-transcripts/2026/02/25/acadia-acad-q4-2025-earnings-call-transcript/) Nuplazid GTN 25.9% reported and 24.6% adjusted. [FY26 guidance slide 19](https://s21.q4cdn.com/549553000/files/doc_earnings/2026/q3/presentation/3Q26-Presentation.pdf#page=19) 22–23%. [Acadia on Part D protected status](https://www.roic.ai/quote/ACAD/transcripts/2016-year/3-quarter). Do not assume comparable coverage for Ulixa.
- [Madrigal Q3 2026 10-Q, Note 4 and income statement](https://www.sec.gov/Archives/edgar/data/1157601/000162828026069145/mdgl-20260930.htm). Nine months net product revenue $1,106.857m. Current provisions $549.431m less $5.336m prior-year reserve release = $544.095m net deductions. Implied GTN = 544.095/(1106.857+544.095) = 32.96%. Current provision alone divided by reconstructed gross is 33.28%. Company-wide Rezdiffra benchmark, not US-only ET evidence. Cross-check only.

## Ex-US timing | 26 December 2026

Model US from 2027, first partial ex-US product sales in 2029 and a wider rollout from 2030, conditional on a 2027 EU filing and success. No confirmed EU application date identified. [EMA paediatric waiver](https://www.ema.europa.eu/en/documents/pip-decision/ema-pe-0000225592-ema-decision-3-january-2025-granting-product-specific-waiver-ulixacaltamide-hydrochloride_en.pdf) is preparatory. [EMA annual report p. 29](https://www.ema.europa.eu/en/documents/annual-report/2025-annual-report-european-medicines-agency_en.pdf#page=29) explains active review, clock stops and Commission approval. [Madrigal](https://ir.madrigalpharma.com/static-files/e2820277-5647-4667-a87f-15639b93cde2#page=30) launched in the US in April 2024 and Germany in September 2025. Model distinct ex-US economics, access and expiry. [Praxis Q3 2026 10-Q](https://www.sec.gov/Archives/edgar/data/1689548/000168954826000089/prax-20260930.htm) grants Greater China rights to Tenacia. Include earned royalties and milestones separately from direct product sales.
