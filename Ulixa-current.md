# Ulixa ET forecast and valuation | 27 December 2026

This checkpoint reconciles the latest screenshots, stated inputs and rounded worldwide revenue series. It preserves the working estimates separately from the older spreadsheets. The original live Excel formulas and final capitalization table were unavailable for verification.

Run `python3 ulixa_snapshot.py` from this directory to print all 24 years, test paid starts, cohort exposure and working capital, and reproduce the valuation. All financial totals below are USD millions unless indicated. The model estimates the contribution of Ulixa in essential tremor alone.

## Revenue projection

The population model converts diagnosed patients into annual prescribing opportunities by treatment history. Paid initiations enter a cohort matrix that measures patient-years, with brand substitution and net pricing determining sales.

| Driver | Working input and calculation |
|---|---|
| US population | 342.471M in 2026 growing 0.8% per year through 2050 |
| Prevalence and diagnosis | 2.6% prevalence, 20% diagnosed in 2026 rising 25 basis points each year |
| Treated | 65% of diagnosed, of whom 40% inadequately controlled or intolerant |
| Inadequately controlled | 35% change treatment annually, 30% mature physician capture |
| Adequately controlled | Zero direct starts while stable and tolerant |
| Untreated | 10% initiate annually, 8% mature physician capture |
| Uptake | Multiply mature capture by 25%, 60%, 80%, 90%, 95% and 100% in 2027–32, then hold flat. Use full precision. |
| Paid conversion | 70% of written starts once. The opportunities are recurrent decisions. The screenshot arithmetic does not explicitly remove existing users. Check repeat starts before treating them as unique new patients. |
| Persistence | 65% at three months, 35% at twelve months, then 60% conditional retention in year two and 80% each year thereafter |
| US WAC and GTN | $75,000 WAC in 2027 with 2.5% annual increases. 35% deductions leave $48,750 at launch. No extra adherence haircut in the reconstruction. |
| Exclusivity | 2041 modeled US generic entry including assumed patent extension. Apply brand share once to all paid molecule years, including refills. |
| Worldwide revenue | [Supplied annual totals](Valuation.md) control the cash flow calculation. The script compares them with US molecule volume times US net price. The ratio includes generic erosion after 2040. |

The [funnel evidence](Ulixa-model-assumptions.md), [segment weights and cohort formula](Ulixa-adoption.md), [price and access research](Ulixa-launch-WAC.md) and [generic substitution sensitivity](ulixa_loe.py) document the rationale. Earlier CSV outputs use different persistence. For the latest matrix, starts in AJ4:BG4 are in persons. AG4:AG7 contain the four retention inputs. Factors AG9:AG32 integrate survival over uniform start dates. The first four factors are 32.98%, 38.54%, 22.30% and 16.87%, then multiply by 80% annually. Sum each column of AJ5:BG28 into row 29. Paid starts and annual paid exposure must use consistent units.

### Peak and commercial checks

2040 gives 2.339M diagnosed, 70,417 written starts, 49,292 paid starts and 78,130 paid patient-years. That is 3.34% of diagnosed patients on a patient-year basis. At $67,202 net per US year this produces $5.251B US sales and $6.563B supplied worldwide sales. The incremental $1.312B is inferred. The approximately 1.25 multiplier is present even in 2027–28. Resolve this against the earlier 2029 ex-US start assumption. Separate licensed sales and incoming royalties. Holding exposure, GTN, growth and that multiplier constant, launch WACs of $25k, $50k and $75k imply approximately $2.19B, $4.38B and $6.56B peak sales.

## Latest operating sheet

The [comparison workbook](outputs/ulixa-et-20261227/Ulixa-ET-Operating-Drivers.xlsx) and [empirical cost work](Ulixa-ET-opex.md) retain the prior $195M + 13% commercial model and flat maintenance R&D. The latest screenshot instead uses the following path. Row numbers are inferred from the visible spacing and earlier notes. Confirm by label. Costs enter as positive deductions.

| Row | Assumption or formula for 2027, filled right through AB |
|---|---|
| 8, 11–13 | Net worldwide sales. COGS 5%, 4%, 3% and then 2% from 2030. Gross profit equals sales less COGS. |
| 16 | R&D $25M in 2027–28 then $10M in 2029. The script infers 2.5% subsequent annual growth from displayed rounded amounts. The old $5M post-LOE suggestion remains unconfirmed. |
| 17–18 | S&M as a share of net sales in 2027–35 is 100%, 40%, 30%, 25%, 22%, 20%, 18%, 16%, 15%. Hold 15% thereafter as a reconstruction assumption. |
| 19–20 | Total operating expenses = E16+E17+E26. EBIT = E13−E19. Assume D&A excluded from other expense inputs and no outbound Ulixa royalty. |
| 23–24 | Normalized tax rate 24.5%. NOPAT = E20−MAX(0,E20)×E23. |
| 26–29 | D&A = 0.4% of sales, capex = 0.6%. Add back D&A only if deducted above. |
| 30 | Change in NWC = 7% × (E8−D8). Assume zero opening NWC and allow negative changes. |
| 33–34 | UFCF = E24+E26−E28−E30. Margin = UFCF / revenue. |
| 36–37 | C5 = 40% approval, applied once to contingent UFCF. Account for unavoidable or failure costs in the respective outcomes. |
| 39–41 | Year-end timing. D39 = (C4−C3)/365 = 4/365, E39 = D39+1. E40 = 1/(1+10.56%)^E39. E41 = E37×E40. |

## Valuation check

Use **10.56% WACC**, replacing the illustrative 9% Needham rate and historical 12% shortcut. Sum E41:AB41 from 2027 onward. The 2026 R&D shown on the sheet is excluded from forward flows. Use −16% nominal residual FCF growth, versus −17.91% observed in the forecast sales series from 2045 to 2050. Review unusual releases of operating capital before extrapolating.

| Item | Reconstructed result |
|---|---:|
| PV of risk-adjusted explicit cash flows | 5,525.63 |
| Risk-adjusted 2050 FCF | 118.76 |
| Terminal value at 2050 = AB37 × (1+g) / (WACC−g) | 375.61 |
| PV of terminal value = terminal value × AB40 | 33.72 |
| Ulixa ET rNPV | 5,559.35 |
| Per provisional share at 29.192176M common plus pre-funded | $190.44 |

The user reported approximately $419M terminal value and $200/share. At 10.56% the $419M would contribute about $37.62M today and implies about $132.48M of risk-weighted 2050 FCF at −16%. Reconcile AB37, post-LOE costs, exact sales, the terminal growth input and actual diluted share count before relying on a precise value. The provisional denominator excludes other possible dilution. With uniform 40% weighting, divide the contribution by 0.40 for the approval case. This remains an asset contribution, not a PRAX target.

## Company valuation still to complete

Add separate relutrigine, elsunersen and other asset values. Deduct shared overhead and unallocated research once. Value realizable tax benefits once, reconcile net cash, other claims and fully diluted shares at the valuation date, and check financing needs. [Corporate tax, probabilities, scenarios and historic DCF](Valuation.md) and [clinical](Clinical.md) and [regulatory](Regulatory.md) notes retain the evidence.

For a new Phase III program the [BIO/Informa/QLS 2011–20 study, Figures 5 and 8b](https://www.bio.org/files/0x0/f62156bc85/clinicaldevelopmentsuccessrates2011_2020.pdf) gives 52.4% overall approval probability, 46.0% for neurology and 56.6% for non-oncology rare diseases. These overlapping cohorts provide context only. Use program-specific information and the actual regulatory stage for each asset.
