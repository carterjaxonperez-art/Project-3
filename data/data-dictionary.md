# Data dictionary — development snapshot

## `tesla-reported-history.csv`

Source: [Tesla 2025 Form 10-K, consolidated statements of operations](https://www.sec.gov/Archives/edgar/data/1318605/000162828026003952/tsla-20251231.htm), filed January 29, 2026, reviewed December 10, 2026. The reporting period is the fiscal year ended December 31 in each row; all amounts are USD millions. These are reported figures, not forecasts. Earlier-year values are those shown in the 2025 filing, including any presentation revisions in that filing. The file is a limited extract, not a complete set of statements.

| Column | Definition |
|---|---|
| `year` | Fiscal year ended December 31. |
| `revenue_usd_millions` | Total reported revenues. |
| `operating_income_usd_millions` | Reported income from operations. |
| `research_development_usd_millions` | Reported research and development expense. |

This file corrects presentation of the historic figures only. It does not replace forecast assumptions, reconcile the equity bridge, establish the appropriate diluted shares, or remove the blocked status of the October 2026 valuation. Its data was publicly filed after December 31, 2025; do not use it in a purported decision made before the filing date.

## `portfolio-prices.csv`

See [portfolio-data-card.md](portfolio-data-card.md). The original retrieval date is unknown. Prices are retained as an educational historical sample and are not certified as complete or current. Vendor adjustments and corporate actions cannot be independently reconstructed from this file.

## `legacy-source-register.csv`

Retained unchanged as an original coursework artifact. Its verification-status labels are historical project claims, not independent confirmation by the capstone. See the [primary-source reconciliation](../docs/primary-source-reconciliation.md) for checks and discrepancies.
