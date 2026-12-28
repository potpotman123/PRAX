# Relutrigine and elsunersen | Diligence summary and rNPV assumptions

28 December 2026 · Valuation date 27 December 2026 · USD · [Reproduce with Python 3](rnpv_validation.py) · [Annual forecast](Annual-Forecast.csv) · Excel tab `Other Pipeline rNPV` in `PRAX V4.xlsx`

**Purpose.** One defensible central value for each of the two assets, to replace the $2.5B "other assets" placeholder in [Valuation.md](../Valuation.md). This is a deliberately light pass. The research effort went into the handful of inputs that move value. Everything else follows the Ulixa workbook conventions (10.56% discount rate, 24.5% tax, year-end discounting, 29.192176M shares).

**Evidence tags.** [E] directly observed · [M] management guidance · [C] comparable-derived · [I] independently calculated · [J] analyst judgment. Items marked *recalled* were not re-verified against a primary source in this pass.

| | Relutrigine | Elsunersen | Combined |
|---|---:|---:|---:|
| Eligible US patients at launch | 30,301 | 490 | 30,790 |
| Launch year | 2028 | 2028 | |
| Peak penetration of eligible | 15% | 50% | |
| Net annual price at launch | $187,500 | $400,000 | |
| Peak worldwide net sales | $1,492M (2040) | $208M (2042) | $1,688M |
| Peak EBIT margin | 82% | 40% | |
| Assumed loss of exclusivity | 2041 | 2043, slow erosion | |
| Probability of approval | 45% | 55% | |
| Unrisked NPV | $3,168M | $145M | $3,313M |
| **Risk-adjusted NPV** | **$1,386M** | **$57M** | **$1,443M** |
| Per share | $47.47 | $1.97 | $49.43 |

The combined $1.44B compares with the $2.5B placeholder used in the pitch and earlier reverse valuation. Vormatrigine (focal epilepsy, Phase 3) is outside this scope and is not valued here. Management guides to $4B peak for it, so the "other pipeline" total is incomplete without it.

## Where this sits against the Street and management

| Source | Relutrigine | Elsunersen |
|---|---|---|
| Management peak sales | >$5B across DEEs. Illustration: $1B at 2,500 SCN2A/8A patients, $5B at 12,500 patients. Planning WAC $400–600k. [Investor Day summary](https://quartr.com/events/praxis-precision-medicines-inc-prax-investor-day-2026_oS61Qehr) [M] | >$1B. ~5,000 addressable patients globally at ASO price analogs. [May 2025 DEE event](https://www.nasdaq.com/press-release/praxis-precision-medicines-highlights-dee-clinical-program-updates-virtual-investor) [M] |
| Sell-side, before the CRL | William Blair: $964M peak in SCN2A/8A, >$5B all indications, 90% probability. Consensus probability cited at Investor Day: 70%. [Benzinga, 9 Dec 2026](https://www.benzinga.com/node/64005273) | William Blair ~$1B peak. Consensus probability 60%. |
| This model | $1.5B peak, 45% | $0.2B peak, 55% |

The gap to the Street is mostly price for relutrigine (management's illustration needs ~$400k net per patient-year across a broad DEE label) and patient count for elsunersen (an independent birth-incidence estimate supports roughly 1,000 US patients, well under what a $1B product needs).

## Relutrigine

**What it is.** Oral small molecule, preferential inhibitor of persistent sodium current, dosed once daily on top of existing antiseizure drugs. [E]

**Evidence.** EMBOLD registrational cohort stopped early for efficacy in late 2025. Sponsor-reported 53% placebo-adjusted reduction in motor seizures (p<0.0002) and 66% more motor seizure-free days (p=0.034). [AES wrap-up](https://www.barchart.com/story/news/36506271/praxis-aes-wrap-up-best-in-class-potential-across-rare-pediatric-and-adult-epilepsies) [E, sponsor-reported]. That primary result pools active treatment periods against four weeks of placebo. The 16-week as-randomized comparison gave p=0.20, per the excerpts in [Regulatory.md](../Regulatory.md). Biological activity looks real. A clean randomized effect size has not been shown.

**Regulatory status.** FDA issued a complete response letter on 15 December 2026, stating EMBOLD could not serve as an adequate and well-controlled study because of its design and analysis. No safety or manufacturing issues were cited. FDA indicated EMERALD might serve as that evidence on resubmission. [Fierce Biotech](https://www.fiercebiotech.com/biotech/praxis-deeply-disappointed-fda-rejects-epilepsy-drug-over-trial-design) · [NeurologyLive](https://www.neurologylive.com/view/fda-rejects-relutrigine-scn2a-scn8a-dee-citing-embold-design) [E]

**EMERALD.** 16-week randomized, double-blind, placebo-controlled Phase 3 in about 200 patients aged 2–65 with a DEE and seizure onset before 12, across 50+ etiologies. Primary analysis is a rank ANCOVA agreed with FDA. Unblinding expected Q1 2027. [AAN abstract](https://www.aan.com/msa/public/events/abstractdetails/62459) · [Clinical Trial Vanguard](https://www.clinicaltrialvanguard.com/news/fda-rejects-relutrigine-nda-for-scn2a-scn8a-epilepsy-emerald-study-key-to-resubmission/) [E]. This is now the gating event for any approval, so the model treats the likely label as broad DEE.

**Probability of approval, 45%.** [J, anchored to benchmarks]

- P(EMERALD positive) ≈ 50%. For: activity in EMBOLD, a conventional parallel design with an agreed analysis. Against: heterogeneous etiologies, a sodium-channel mechanism that may not help every DEE, and an as-randomized EMBOLD result that missed.
- P(approval | positive) ≈ 85–90%, given no safety or CMC findings.
- P(eventual approval | negative) ≈ 10% inside the forecast window, needing a new SCN2A/8A trial.
- 0.5 × 0.875 + 0.5 × 0.10 ≈ 0.49, rounded down to 45% for management's dispute with FDA over the existing data.
- Cross-checks: 31% of resubmitted applications with efficacy-only deficiencies were eventually approved ([Nature Reviews Drug Discovery](https://www.nature.com/articles/nrd4272)); Phase 3 likelihood of approval is 46.0% in neurology and 56.6% in non-oncology rare disease (BIO/Informa/QLS, cited in [Ulixa-current.md](../Ulixa-current.md)).

**Launch, 2028.** Q1 2027 readout, mid-2027 resubmission, six-month class 2 review. 2028 is modeled as a partial year. [J]

**Patients.**

| Step | Value | Basis |
|---|---:|---|
| US broad-DEE population | 200,000 | Management target population "exceeding 200,000" [M]. SCN2A/8A alone: management has cited ~5,000 and later "at least 10,000". Independent check: SCN8A-related disorders ~1 in 56,000 births, ~65 US births a year, prevalence 2.96 per 100,000 ([Orphanet J Rare Dis 2025](https://link.springer.com/article/10.1186/s13023-025-03672-w)); SCN2A-related disorders reported at 1 in 78,000, likely an underestimate ([Human Disease Genes](https://humandiseasegenes.nl/scn2a/professionals)). Those rates cover all phenotypes, so the DEE subset is smaller than management's count. |
| Diagnosed under specialist care | 50% | [J] |
| Meets label and payer criteria | 30% | [J] High motor-seizure burden on background therapy, as in EMERALD. |
| Eligible | ~30,000 | |
| Peak share on paid therapy | 15% | [C] Persistence is inside this number. No separate retention or paid-conversion haircut. |
| Peak US patients | ~4,800 | Management's own illustration uses 12,500. |

**Price.** $250,000 WAC, 25% gross-to-net, 2% annual increases after launch. [J] Management plans $400–600k. No marketed antiseizure drug is near that; Fintepla and Ztalmy list in the low-to-mid $100k range (*recalled*). A broad DEE label with inexpensive generic alternatives and Medicaid-heavy pediatric coverage argues for a discount to the ultra-orphan corridor. This is the single most important judgment in the model: at +60% price the rNPV is $2.5B, at −40% it is $0.6B.

**Other inputs.** Ex-US at 30% of US from 2031. COGS 5% falling to 3%. No royalty identified [E, absence of disclosure]. R&D $60M in 2027, $30M in 2028, $15M a year after. Selling costs fixed-dollar at $150M a year from 2029 growing 3%. Loss of exclusivity assumed 2041 with oral small-molecule erosion; patent expiry was not verified in this pass. [J]

## Elsunersen

**What it is.** Intrathecal antisense oligonucleotide that lowers SCN2A expression, for early-seizure-onset gain-of-function SCN2A DEE. Dosed every four weeks in the trial. Developed with Ionis and RogCon. [E]

**Evidence.** EMBRAVE Part A: nine patients aged 2–12 randomized 3:1 to drug or sham for 24 weeks. 77% placebo-adjusted seizure reduction (p=0.015, 95% CI 33–92), 57% with at least one 28-day seizure-free period, no drug-related serious events. [Praxis release, 6 April 2026](https://investors.praxismedicines.com/news-releases/news-release-details/praxis-precision-medicines-announces-positive-results-embrave) [E, sponsor-reported]. Breakthrough Therapy designation followed in June 2026. The registrational EMBRAVE3 study is single-arm and baseline-controlled in about 30 patients over 24 weeks. [NeurologyLive, AES 2026](https://www.neurologylive.com/view/elsunersen-shows-durable-seizure-control-early-onset-scn2a-dee) [E]. Nine patients and a single-arm pivotal leave regression to the mean and natural-history variability as live concerns. Developmental benefit is suggested, not established.

**Probability of approval, 55%.** [J] Genetically validated target, sham-controlled signal, Breakthrough status and precedent for small-trial antisense approvals in severe neurological disease support a figure above the 46% neurology benchmark. A baseline-controlled pivotal reviewed by the division that just rejected relutrigine over design and analysis holds it below the 60% the Street was using.

**Launch, 2028.** Pivotal data and filing in 2027, priority review. [M, with judgment]

**Patients.** ~1,000 US prevalent [I]. Early-onset gain-of-function DEE at roughly 1–2 per 100,000 births (*recalled* from the SCN2A literature; verify) × ~3.6M US births, less childhood mortality. 60% genetically confirmed, 80% suitable for repeated intrathecal dosing → ~490 eligible. 50% peak share → ~280 US patients. Management's ~5,000 global figure implies a larger pool.

**Price.** $500,000 blended WAC, 20% gross-to-net. [C] Qalsody costs about $185,000 a year after loading in the US ([BriefGlance](https://briefglance.com/articles/a-new-hope-for-als-faces-a-hard-economic-reality-in-canada)), having launched at over $14,000 a dose ([Endpoints](https://endpts.com/?p=406956)). Spinraza maintenance is about $375,000 (*recalled*). The premium reflects an ultra-rare pediatric population. No separate loading-year price; immaterial at this scale.

**Licensing.** [E]
- Ionis: royalties in the low-20s percent of worldwide net sales ([S-1/A, October 2020](https://www.sec.gov/Archives/edgar/data/1689548/000119312520266699/d945651ds1a.htm)); a $6.9M milestone was paid in July 2023 ([FY2024 10-K](https://www.sec.gov/Archives/edgar/data/1689548/000168954825000040/prax-20241231.htm)). Remaining milestone amounts are redacted. Model: 22% royalty and a $15M approval milestone proxy.
- RogCon: one-time $3.0M milestone plus a share of net profits, described as mid-teens in the [FY2023 10-K](https://www.sec.gov/Archives/edgar/data/1689548/000168954824000034/prax-20231231.htm) and low-double-digit in the FY2024 10-K. Model: 12%. Praxis's general counsel co-founded RogCon (see the company audit).
- Together these take about a third of revenue before operating costs, which is why a positive trial still yields a small asset.

**Other inputs.** COGS 8%. R&D $50M in 2027, $25M in 2028, $15M a year after. Selling costs $25M a year. Exclusivity through 2042, then slow erosion since no generic antisense precedent exists. [J]

## Risk adjustment

Cash flows before first revenue are counted at 100%, since trial and filing costs are spent whether or not approval follows. From launch, each year's free cash flow is multiplied once by the approval probability. Losses carry no tax benefit at asset level. Corporate overhead and net operating losses stay at company level.

## Sensitivities (rNPV, USD millions)

| Change | Relutrigine | Elsunersen |
|---|---:|---:|
| Central | 1,386 | 57 |
| Approval probability −15 / +15 points | 900 / 1,872 | 28 / 87 |
| Launch one / two years later | 1,167 / 970 | 49 / 42 |
| Price −40% / +60% | 634 / 2,506 | −48 / 214 |
| Peak penetration halved / doubled | 446 / 3,254 | −76 / 317 |

Terminal value is 1% and 9% of rNPV respectively.

## What this means for the thesis

- If Ulixa is never approved, these two assets plus $1.29B of September liquidity come to about $2.7B, or roughly $94 a share, before vormatrigine, overhead and burn. That is the floor this work supports, against a $338 stock.
- Relutrigine carries nearly all of it and rests on one binary readout in Q1 2027. A positive EMERALD would lift its value toward the unrisked $3.2B (about $108 a share); a miss takes it close to zero.
- Elsunersen is immaterial to the equity on these numbers.
- Not modeled: priority review vouchers (both programs hold Rare Pediatric Disease designations; a voucher has recently been worth on the order of $150M, and Ionis may share in elsunersen's), vormatrigine, and the earlier antisense programs.

## Open items

1. Verify relutrigine and elsunersen patent expiries and the current Ionis royalty wording in the FY2025 10-K.
2. Replace the recalled comparator prices and the SCN2A incidence range with primary citations.
3. Read the full late-cycle meeting minutes in the [21 December 8-K exhibit](https://www.sec.gov/Archives/edgar/data/1689548/000168954826000101/exhibit991.htm). That page could not be retrieved in this pass; the relutrigine statistics above rely on the excerpts already in Regulatory.md.
4. Update both probabilities when EMERALD and EMBRAVE3 read out.
