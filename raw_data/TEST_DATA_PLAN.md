# Test Data Generation Plan
## ESU Adaptive Multi-Agent Financial Data Pipeline

---

## 1. Overview

This plan describes the generation of synthetic financial data for **8 suppliers**, producing **52 files total** (5–8 per supplier) covering fiscal years 2017–2024. The data is modelled on real-world financial statement structure (Income Statement, Balance Sheet, Cash Flow Statement) and introduces realistic heterogeneity, data quality issues, and structural differences across suppliers.

**Design principles:**
- Each supplier represents a different data vendor with different coverage, formats, naming, and quality characteristics
- Year-over-year data reflects realistic corporate dynamics (churn, growth, decline)
- Validation and transformation scenarios from `data_combinations.xlsx` are injected at controlled rates
- Data should look like actual financial statements — magnitudes, ratios, and sector patterns are realistic

---

## 2. Company Universe

### Base Universe Design

The generator maintains a **master company pool** of ~1.2 million synthetic companies, stratified by:

| Tier | Description | Count | Market Cap Range |
|------|-------------|-------|-----------------|
| Mega-cap | Global blue-chips (AAPL-scale) | 50 | $500B–$3T |
| Large-cap | S&P 500 equivalents | 500 | $10B–$500B |
| Mid-cap | Russell 1000 equivalents | 2,000 | $2B–$10B |
| Small-cap | Russell 2000 equivalents | 10,000 | $300M–$2B |
| Micro-cap | OTC / regional markets | 100,000 | $10M–$300M |
| Nano/private | Private companies, regional exchanges | 1,100,000 | $1M–$50M |

Each company is assigned: `ticker` (1–5 chars), `company_name`, `sector` (GICS), `country`, `currency`, `listing_status`, `fiscal_year_end`.

### Year-over-Year Churn Rules (applied per supplier's coverage slice)

Each annual file applies these rules to the previous year's company list:

| Rule | Rate | Implementation |
|------|------|----------------|
| Remove companies (delisted, acquired, bankrupt) | 10% | Random selection, weighted toward micro-cap |
| Add new companies (IPOs, new coverage) | 10% of previous count | Drawn from master pool |
| Strong positive growth | 10% of survivors | Revenue +20% to +150%, net_income improvement |
| Negative impact (losses, restructuring) | 20% of survivors | Revenue –5% to –40%, net_income may turn negative |
| Normal fluctuation | 70% of survivors | Revenue ±40%, correlated with sector macro trends |

### Sector Macro Overlays (applied by year)

| Year | Macro Theme | Winners | Losers |
|------|-------------|---------|--------|
| 2018 | Tech boom, rate rises | IT, Financials | Utilities, REITs |
| 2019 | Late cycle, trade war | Healthcare, Consumer Staples | Industrials, Materials |
| 2020 | COVID shock + recovery | Tech, E-commerce, Pharma | Retail, Travel, Energy |
| 2021 | Recovery boom | Energy, Financials, Consumer | Supply chain (Industrials) |
| 2022 | Inflation + rate hikes | Energy, Commodities | Tech (P/E compression), REITs |
| 2023 | AI boom, rate plateau | IT (AI plays), Healthcare | Regional Banks, CRE |
| 2024 | Soft landing | Broad market, Utilities recovery | China-exposed |

---

## 3. Supplier Profiles

### Supplier 1 — QuantFeed Global
| Attribute | Value |
|-----------|-------|
| **Format** | CSV |
| **Identifier** | Ticker symbol (`AAPL`, `MSFT`) |
| **Coverage** | Global (US + ADRs + major international exchanges) |
| **Statement types** | Full: Income Statement + Balance Sheet + Cash Flow + Ratios |
| **Record scale** | ~1,000,000–1,100,000 per year |
| **Years** | 2018, 2019, 2020, 2021, 2022, 2023, 2024 (7 files) |
| **Currency** | All values normalized to USD millions |
| **Fiscal year** | Calendar year (Dec 31) for all |

**Column Schema (35 fields):**
```
ticker, company_name, exchange, sector, sub_sector, country, currency_reported,
fiscal_year, market_cap_usd_m, revenue_usd_m, cost_of_goods_sold_usd_m, gross_profit_usd_m,
operating_expenses_usd_m, ebitda_usd_m, ebit_usd_m, interest_expense_usd_m,
pretax_income_usd_m, tax_expense_usd_m, net_income_usd_m, eps_basic, eps_diluted,
shares_outstanding_m, dividends_per_share, total_assets_usd_m, current_assets_usd_m,
total_liabilities_usd_m, current_liabilities_usd_m, total_equity_usd_m, total_debt_usd_m, cash_usd_m,
operating_cf_usd_m, investing_cf_usd_m, financing_cf_usd_m, capex_usd_m, employees
```

**Injected Data Issues (Target Error Rate: ~3% of rows):**
| Issue | Rate | Validation Rule Triggered |
|-------|------|--------------------------|
| Scientific notation in large revenue fields (`1.23e8`) | 0.5% | `scientific_notation_check` |
| Null market_cap for recently delisted companies | 1.0% | `missing_market_cap`, `null_in_mandatory_numeric` |
| Currency symbol contamination (`$1,234`) in small int fields | 0.3% | `currency_symbol_contamination` |
| Comma-formatted numbers (`1,234,567`) in 0.2% of rows | 0.2% | `comma_in_number` |
| Revenue jump >300% (acquisition year, unflagged) | 0.3% | `acquisition_spike_flag`, `revenue_growth_reasonability` |
| Duplicate company+year (restatement, unlabelled) | 0.2% | `duplicate_company_year` |
| Sector mismatch (company recategorized mid-history) | 0.3% | `company_category_consistency` |
| Balance sheet identity violation (assets ≠ liabilities + equity) within rounding | 0.2% | `equity_identity` |

**Transformations required:**
- `unit_millions_to_raw`: column header says "USD M", values need multiplying by 1e6
- `scientific_to_decimal`
- `remove_currency_symbols`
- `remove_commas_from_numbers`
- `derive_gross_margin`, `derive_net_margin`, `derive_ebitda_margin`

---

### Supplier 2 — NorthstarData Analytics
| Attribute | Value |
|-----------|-------|
| **Format** | CSV |
| **Identifier** | Ticker symbol |
| **Coverage** | US and Canadian equities only |
| **Statement types** | Income Statement + Key Ratios only (no Balance Sheet, no Cash Flow) |
| **Record scale** | ~480,000–530,000 per year |
| **Years** | 2019, 2020, 2021, 2022, 2023, 2024 (6 files) |
| **Currency** | USD (US companies) and CAD (Canadian companies, unflagged) |
| **Fiscal year** | Mix of calendar year and non-December fiscal years |

**Column Schema (18 fields):**
```
Ticker, CompanyName, Sector, Country, ReportYear, FiscalYearEnd,
Sales, GrossProfit, OperatingIncome, EBITDA, NetIncome, EPS,
MarketCap, PE_Ratio, PB_Ratio, PS_Ratio, GrossMarginPct, NetMarginPct
```

**Injected Data Issues (Target Error Rate: ~8% of rows):**
| Issue | Rate | Validation/Transform Rule |
|-------|------|--------------------------|
| CAD values mixed with USD without currency flag | 2.0% | `currency_consistency`, `currency_normalization` |
| Fiscal year end not December (FY end in March, June, Sept) | 15% of companies | `fiscal_year_consistency`, `year_as_text_check` |
| Percentage sign in margin fields (`"25.3%"`) | 3.0% | `remove_percentage_sign`, `decimal_format_check` |
| PE_Ratio as negative (loss-making companies, should be flagged) | 2.0% | `roe_range`, `business logic` |
| Bracket notation for negative income `(1234)` | 1.5% | `bracket_to_negative`, `negative_sign_format` |
| "N/A" or "-" for missing ratios | 2.0% | `normalize_null_representations` |
| ReportYear as "FY2022" text | 1.0% | `fiscal_year_label` |
| Missing EPS when net income is present | 0.5% | `missing_eps` |

**Transformations required:**
- `bracket_to_negative`, `remove_percentage_sign`
- `fiscal_year_label` (FY2022 → 2022)
- `normalize_null_representations`
- `currency_conversion` (CAD → USD using annual avg rate)
- `fill_eps_from_ni_shares` (derive where missing)

---

### Supplier 3 — EuroMetrics Financial Data
| Attribute | Value |
|-----------|-------|
| **Format** | CSV |
| **Identifier** | **Company name only** (no ticker — 2 of 8 suppliers use name only) |
| **Coverage** | European equities (EU27 + UK + Switzerland + Norway) |
| **Statement types** | Balance Sheet + Cash Flow only (no Income Statement) |
| **Record scale** | ~230,000–270,000 per year |
| **Years** | 2020, 2021, 2022, 2023, 2024 (5 files) |
| **Currency** | Original local currency (EUR, GBP, CHF, SEK, NOK) — NOT converted |
| **Fiscal year** | Calendar year |

**Column Schema (22 fields):**
```
organisation_name, sector_code, country_iso, reporting_currency,
reporting_period, total_assets, intangible_assets, tangible_assets,
current_assets, cash_and_equivalents, total_liabilities, long_term_debt,
short_term_debt, current_liabilities, shareholders_equity, retained_earnings,
minority_interest, cash_from_operations, cash_from_investments,
cash_from_financing, net_change_in_cash, capital_expenditure
```

**Injected Data Issues (Target Error Rate: ~12% of rows):**
| Issue | Rate | Validation/Transform Rule |
|-------|------|--------------------------|
| Multi-currency in same file without conversion | 100% (feature) | `currency_normalization`, `currency_conversion` |
| Company names with special European chars (`Société Générale`) | 5% | `encoding_check`, `company_name_length` |
| European date format for reporting_period (`31.12.2022`) | 100% (feature) | `european_date` |
| Balance sheet identity violation (assets ≠ liabilities + equity) | 3% | `equity_identity` |
| Sector code using SIC not GICS (`2911` instead of `Energy`) | 100% (feature) | `sector_to_gics`, `sector_normalization` |
| Null shareholders_equity (holding companies) | 2% | `null_equity` |
| Duplicate organisation_name across years (name change not flagged) | 1% | `company_category_consistency` |
| Negative current_assets (error in source) | 0.5% | `range` checks |

**Transformations required:**
- `european_date` → ISO date
- `currency_conversion` (all to USD at year-avg FX rate)
- `sector_to_gics` (SIC code → GICS name)
- `derive_working_capital`
- `fill_equity_from_assets_liabilities` (where missing)

---

### Supplier 4 — AsiaLink Pacific Financials
| Attribute | Value |
|-----------|-------|
| **Format** | XML |
| **Identifier** | **Company name only** (local names, sometimes romanized) |
| **Coverage** | Japan, China, South Korea, Australia, India, Singapore |
| **Statement types** | Income Statement only — but with **local terminology** |
| **Record scale** | ~90,000–110,000 per year |
| **Years** | 2019, 2020, 2021, 2022, 2023, 2024 (6 files) |
| **Currency** | Local currencies (JPY, CNY, KRW, AUD, INR, SGD) — unconverted |
| **Fiscal year** | Japan: March 31, Australia: June 30, others: Dec 31 — MIXED |

**XML Schema (field naming deliberately different):**
```xml
<company>
  <company_full_name>Toyota Motor Corporation</company_full_name>
  <industry_classification>Automobiles</industry_classification>
  <nation>Japan</nation>
  <reporting_currency>JPY</reporting_currency>
  <fiscal_year_end>2023-03-31</fiscal_year_end>
  <turnover>37154298</turnover>           <!-- = revenue -->
  <cost_of_sales>29065123</cost_of_sales> <!-- = COGS -->
  <gross_earnings>8089175</gross_earnings><!-- = gross_profit -->
  <selling_general_admin>4012345</selling_general_admin>
  <profit_before_interest_tax>2345678</profit_before_interest_tax> <!-- = EBIT -->
  <finance_costs>123456</finance_costs>   <!-- = interest_expense -->
  <profit_before_tax>2222222</profit_before_tax>
  <tax_charge>555555</tax_charge>
  <profit_after_tax>1666667</profit_after_tax> <!-- = net_income -->
  <basic_earnings_per_share>12.34</basic_earnings_per_share>
  <headcount>370000</headcount>          <!-- = employees -->
</company>
```

**Injected Data Issues (Target Error Rate: ~15% of rows):**
| Issue | Rate | Validation/Transform Rule |
|-------|------|--------------------------|
| Field names completely different (requires name mapping agent) | 100% (feature) | AI Rule Mapper Agent |
| Fiscal year end varies by country (March, June, Dec) | ~30% non-Dec | `fiscal_year_consistency` |
| Japanese company names in Kanji (encoding) | 15% | `encoding_check`, `non_ascii_values` |
| Values in full local currency (JPY × 1 = very large numbers) | 100% | `unit_millions_to_raw` (inverted — already full) |
| Gross earnings > turnover (data entry error) | 0.5% | `gross_profit_calc`, `revenue_gt_gross_profit` |
| Null profit_after_tax where company had a loss (left blank) | 2% | `null_in_mandatory_numeric` |
| Duplicate company entries (same company, two fiscal year definitions) | 1% | `duplicate_company_year` |
| XML malformed attributes in 0.1% of records | 0.1% | Parser-level |

**Transformations required:**
- Field name mapping (AI agent: `turnover` → `revenue`, `profit_after_tax` → `net_income`, etc.)
- `currency_conversion` (JPY, CNY, KRW, etc. → USD)
- `fiscal_year_consistency` normalization
- `company_name_non_numeric` / encoding clean

---

### Supplier 5 — PremiumFundamentals Pro
| Attribute | Value |
|-----------|-------|
| **Format** | XLSX |
| **Identifier** | Ticker symbol |
| **Coverage** | Global (most comprehensive — includes private company estimates) |
| **Statement types** | Full: P&L + BS + CF + Extended Ratios + ESG scores |
| **Record scale** | ~720,000–780,000 per year |
| **Years** | 2017, 2018, 2019, 2020, 2021, 2022, 2023, 2024 (8 files) |
| **Currency** | USD (all converted, conversion rate included) |
| **Fiscal year** | Calendar year normalized |

**Column Schema (42 fields — most comprehensive):**
```
Ticker, Company, Exchange, GICS_Sector, GICS_Sub_Industry, Country, Currency_Original,
FX_Rate_to_USD, Year, Market_Cap_B_USD, Revenue_M_USD, COGS_M_USD, Gross_Profit_M_USD,
SGA_M_USD, RD_Expense_M_USD, Operating_Income_M_USD, EBITDA_M_USD, Interest_Expense_M_USD,
PreTax_Income_M_USD, Tax_Rate_Pct, Net_Income_M_USD, EPS_Basic, EPS_Diluted,
DPS, Shares_Basic_M, Shares_Diluted_M, Total_Assets_M_USD, Current_Assets_M_USD,
Inventory_M_USD, Receivables_M_USD, Cash_M_USD, Total_Liabilities_M_USD,
Current_Liabilities_M_USD, LongTerm_Debt_M_USD, ShortTerm_Debt_M_USD, Equity_M_USD,
Operating_CF_M_USD, Investing_CF_M_USD, Financing_CF_M_USD, Capex_M_USD,
FCF_M_USD, Employees, ESG_Score
```

**Injected Data Issues (Target Error Rate: ~5% of rows):**
| Issue | Rate | Validation/Transform Rule |
|-------|------|--------------------------|
| ESG_Score as text ("Not Rated", "N/R") | 3% | `normalize_null_representations`, `decimal_format_check` |
| Tax_Rate_Pct > 100 (data error) | 0.3% | `range` check |
| Revenue in billions not millions (unit label says M but value is in B) | 0.5% | `unit_billions_to_raw`, `market_cap_vs_revenue` |
| Negative total_assets (balance sheet error) | 0.2% | `total_assets_floor` |
| FCF_M_USD inconsistent with Operating_CF - Capex | 1.0% | `free_cash_flow_check` |
| RD_Expense_M_USD > Revenue (clearly wrong) | 0.1% | cross-field check |
| Shares_Basic_M as 0 for active companies | 0.3% | `missing_eps`, `eps_calc` |
| Balance sheet identity broken by rounding errors | 0.8% | `equity_identity` |

**Transformations required:**
- `unit_millions_to_raw` (where mislabelled as billions)
- `normalize_null_representations` (ESG_Score)
- `derive_roe`, `derive_roa`, `derive_current_ratio` (not in source)
- `round_to_2dp` on all ratio fields

---

### Supplier 6 — EmergingEdge Market Data
| Attribute | Value |
|-----------|-------|
| **Format** | XLSX |
| **Identifier** | **Company name only** |
| **Coverage** | Emerging markets: Brazil, Mexico, India, Indonesia, South Africa, Turkey, Egypt |
| **Statement types** | Balance Sheet only (highly detailed asset/liability breakdown) |
| **Record scale** | ~45,000–55,000 per year |
| **Years** | 2020, 2021, 2022, 2023, 2024 (5 files) |
| **Currency** | Local currency (BRL, MXN, INR, IDR, ZAR, TRY, EGP) — high inflation distortion |
| **Fiscal year** | Calendar year |

**Column Schema (28 fields):**
```
company_name, sector, country, currency, reporting_year,
fixed_assets, intangible_assets, right_of_use_assets, investment_properties,
investments_in_associates, other_non_current_assets, total_non_current_assets,
inventories, trade_receivables, other_current_assets, cash_and_cash_equivalents, total_current_assets,
total_assets, long_term_borrowings, deferred_tax_liabilities, other_non_current_liabilities,
total_non_current_liabilities, short_term_borrowings, trade_payables,
other_current_liabilities, total_current_liabilities, total_liabilities,
total_equity
```

**Injected Data Issues (Target Error Rate: ~18% of rows):**
| Issue | Rate | Validation/Transform Rule |
|-------|------|--------------------------|
| Turkish Lira values distorted by hyperinflation (TRY) | 100% for TRY | `currency_conversion`, inflation adjustment needed |
| Company names with accented chars (ã, ç, ñ, ş) | 20% | `encoding_check` |
| All-caps company names (`PETROBRAS DISTRIBUIDORA`) | 15% | `titlecase_company` |
| NULL values for sub-line items (company doesn't have that asset type) | 8% | `null_check` (flagged as expected, not error) |
| Total asset identity broken (sum of lines ≠ total) | 4% | `equity_identity`, `balance_sheet_completeness` |
| Duplicate company name with slightly different spelling | 3% | `duplicate_company_year`, `company_name_length` |
| Zero equity (state-owned enterprises) | 1% | `zero_where_not_expected`, `equity_negative_flag` |
| reporting_year as text ("2022 Annual") | 2% | `fiscal_year_label` |

**Transformations required:**
- `currency_conversion` (all to USD) — note TRY requires inflation-adjusted rate
- `titlecase_company`
- `normalize_null_representations`
- `fiscal_year_label`
- `derive_working_capital` = total_current_assets - total_current_liabilities

---

### Supplier 7 — AlphaReports Premium PDF
| Attribute | Value |
|-----------|-------|
| **Format** | PDF (tabular, machine-readable) |
| **Identifier** | Ticker symbol |
| **Coverage** | Curated list of S&P 500 + FTSE 100 + DAX 40 + CAC 40 blue-chips |
| **Statement types** | Income Statement + Key Ratios (premium curated, high quality) |
| **Record scale** | ~4,800–5,200 per year |
| **Years** | 2020, 2021, 2022, 2023, 2024 (5 files) |
| **Currency** | USD (all converted) |
| **Fiscal year** | Calendar year normalized |

**Column Schema (20 fields, extracted from PDF tables):**
```
Ticker, CompanyName, Index, Country, ReportingYear,
Revenue_USD_M, GrossProfit_USD_M, OperatingIncome_USD_M, NetIncome_USD_M, EBITDA_USD_M,
EPS, DividendsPerShare, PayoutRatio, PE_Ratio, EV_EBITDA,
GrossMargin_Pct, OperatingMargin_Pct, NetMargin_Pct, ROE_Pct, ROA_Pct
```

**Injected Data Issues (Target Error Rate: ~6% — PDF extraction artefacts):**
| Issue | Rate | Validation/Transform Rule |
|-------|------|--------------------------|
| PDF OCR misread: `0` → `O`, `1` → `l` in numeric fields | 1.5% | `decimal_format_check`, `revenue_numeric` |
| Column misalignment (row slips one column) | 0.5% | Cross-field checks catch implausible values |
| Hyphen (`-`) used for both negative and "not available" | 2.0% | `normalize_null_representations`, `bracket_to_negative` |
| Percentage already in decimal form for some ratios (`0.25` vs `25.0`) | 1.5% | `percentage_decimal` |
| Merged cells causing duplicate row extraction | 0.5% | `duplicate_company_year` |

**Transformations required:**
- `normalize_null_representations` (hyphen ambiguity)
- `percentage_decimal` (inconsistent % representation)
- `remove_commas_from_numbers`
- `derive_enterprise_value`, `derive_price_earnings`

---

### Supplier 8 — SnapshotDB Image Uploads
| Attribute | Value |
|-----------|-------|
| **Format** | JPEG (photograph of a printed financial table) |
| **Identifier** | **Company name only** |
| **Coverage** | Small regional market: 40–80 companies from GCC region (UAE, Saudi, Kuwait) |
| **Statement types** | Mixed — whatever is in the photographed table (varies year to year) |
| **Record scale** | 40–80 records per year |
| **Years** | 2020, 2021, 2022, 2023, 2024 (5 files) |
| **Currency** | AED, SAR, KWD — mixed |
| **Fiscal year** | Calendar year (mostly) |

**Column Schema (varies by image — approximate 12–16 fields):**
```
Company Name, Country, Year, Currency,
Total Revenue, Net Profit, Total Assets, Total Equity,
EPS, Market Capitalisation, Sector, Number of Staff
[Some years add: Dividend Yield, P/E Ratio, Debt Ratio]
```

**Injected Data Issues (Target Error Rate: ~25% — image OCR limitations):**
| Issue | Rate | Validation/Transform Rule |
|-------|------|--------------------------|
| OCR misread numbers (poor image quality) | 8% | `revenue_numeric`, `decimal_format_check` |
| Column headers OCR'd incorrectly | 3% per file | Requires header normalization |
| Missing fields (table partially outside frame) | 5% | `missing_revenue`, `income_statement_completeness` |
| Comma vs period as decimal separator (regional) | 4% | `comma_in_number`, `decimal_format_check` |
| Currency mixed (AED and SAR both as numbers) | 3% | `currency_consistency` |
| Company name with Arabic characters garbled | 6% | `encoding_check` |

**Transformations required:**
- `normalize_null_representations`
- `currency_normalization` + `currency_conversion`
- `titlecase_company`
- `comma_in_number` (period/comma decimal ambiguity for GCC region)

---

## 4. File Inventory (52 Files Total)

| # | Supplier | Format | Year | Est. Records | Error Rate | Key Issues |
|---|----------|--------|------|-------------|------------|------------|
| 1 | QuantFeed | CSV | 2018 | 980,000 | 3% | Scientific notation, unit labels |
| 2 | QuantFeed | CSV | 2019 | 1,020,000 | 3% | Currency contamination |
| 3 | QuantFeed | CSV | 2020 | 1,050,000 | 3% | Acquisition spikes (COVID era) |
| 4 | QuantFeed | CSV | 2021 | 1,080,000 | 3% | Duplicates (restatements) |
| 5 | QuantFeed | CSV | 2022 | 1,060,000 | 3% | Sector recategorizations |
| 6 | QuantFeed | CSV | 2023 | 1,090,000 | 3% | Balance sheet identity |
| 7 | QuantFeed | CSV | 2024 | 1,100,000 | 3% | Mixed errors |
| 8 | NorthstarData | CSV | 2019 | 478,000 | 8% | Bracket negatives, CAD/USD mix |
| 9 | NorthstarData | CSV | 2020 | 465,000 | 8% | FY labels, % sign in margins |
| 10 | NorthstarData | CSV | 2021 | 502,000 | 8% | N/A placeholders |
| 11 | NorthstarData | CSV | 2022 | 518,000 | 8% | Fiscal year non-Dec |
| 12 | NorthstarData | CSV | 2023 | 525,000 | 8% | Mixed issues |
| 13 | NorthstarData | CSV | 2024 | 531,000 | 8% | PE ratios for loss-makers |
| 14 | EuroMetrics | CSV | 2020 | 228,000 | 12% | SIC codes, EUR dates, multi-currency |
| 15 | EuroMetrics | CSV | 2021 | 244,000 | 12% | Special chars (German, French) |
| 16 | EuroMetrics | CSV | 2022 | 257,000 | 12% | BS identity issues |
| 17 | EuroMetrics | CSV | 2023 | 265,000 | 12% | Null equity (holding cos) |
| 18 | EuroMetrics | CSV | 2024 | 270,000 | 12% | Mixed errors |
| 19 | AsiaLink | XML | 2019 | 88,000 | 15% | Field name mismatch, Kanji |
| 20 | AsiaLink | XML | 2020 | 90,000 | 15% | Fiscal year mix (Mar/Jun/Dec) |
| 21 | AsiaLink | XML | 2021 | 94,000 | 15% | JPY scale (very large numbers) |
| 22 | AsiaLink | XML | 2022 | 99,000 | 15% | Gross > revenue errors |
| 23 | AsiaLink | XML | 2023 | 103,000 | 15% | Duplicates |
| 24 | AsiaLink | XML | 2024 | 107,000 | 15% | Mixed encoding issues |
| 25 | PremiumFundamentals | XLSX | 2017 | 718,000 | 5% | ESG text values, unit label issues |
| 26 | PremiumFundamentals | XLSX | 2018 | 728,000 | 5% | FCF inconsistency |
| 27 | PremiumFundamentals | XLSX | 2019 | 741,000 | 5% | BS identity rounding |
| 28 | PremiumFundamentals | XLSX | 2020 | 748,000 | 5% | Zero shares outstanding |
| 29 | PremiumFundamentals | XLSX | 2021 | 755,000 | 5% | Tax rate > 100% |
| 30 | PremiumFundamentals | XLSX | 2022 | 762,000 | 5% | Revenue B vs M mislabel |
| 31 | PremiumFundamentals | XLSX | 2023 | 770,000 | 5% | Mixed issues |
| 32 | PremiumFundamentals | XLSX | 2024 | 779,000 | 5% | Mixed issues |
| 33 | EmergingEdge | XLSX | 2020 | 45,200 | 18% | All-caps names, TRY inflation |
| 34 | EmergingEdge | XLSX | 2021 | 47,800 | 18% | Accented chars, null sub-lines |
| 35 | EmergingEdge | XLSX | 2022 | 50,100 | 18% | BS identity broken |
| 36 | EmergingEdge | XLSX | 2023 | 52,400 | 18% | Zero equity (SOEs) |
| 37 | EmergingEdge | XLSX | 2024 | 53,800 | 18% | Mixed errors |
| 38 | AlphaReports | PDF | 2020 | 4,800 | 6% | OCR misread, hyphen ambiguity |
| 39 | AlphaReports | PDF | 2021 | 4,900 | 6% | Column misalignment |
| 40 | AlphaReports | PDF | 2022 | 5,000 | 6% | % decimal inconsistency |
| 41 | AlphaReports | PDF | 2023 | 5,100 | 6% | Merged cell duplicates |
| 42 | AlphaReports | PDF | 2024 | 5,200 | 6% | Mixed OCR artefacts |
| 43 | SnapshotDB | JPEG | 2020 | 42 | 25% | OCR errors, partial table |
| 44 | SnapshotDB | JPEG | 2021 | 55 | 25% | Decimal separator ambiguity |
| 45 | SnapshotDB | JPEG | 2022 | 63 | 25% | Mixed Arabic/English names |
| 46 | SnapshotDB | JPEG | 2023 | 71 | 25% | Missing fields (cut-off) |
| 47 | SnapshotDB | JPEG | 2024 | 78 | 25% | Currency mix (AED/SAR) |

> **Total: 47 files** (3 suppliers have 6–8 files; the rest have 5 each = 7+6+5+6+8+5+5+5 = 47)

---

## 5. Financial Realism Guidelines

### Income Statement — Realistic Ranges by Sector

| Metric | IT | Financials | Energy | Healthcare | Consumer |
|--------|----|-----------|--------|-----------|---------|
| Gross Margin | 40–80% | 60–90% (NII-based) | 20–50% | 45–75% | 20–40% |
| EBITDA Margin | 20–40% | 30–50% | 15–35% | 15–35% | 8–20% |
| Net Margin | 15–30% | 20–35% | 5–20% | 10–25% | 2–10% |
| Revenue Growth (normal) | 8–20% | 3–10% | –10–+30% | 5–15% | 2–8% |

### Balance Sheet — Realistic Ratios

| Metric | Typical Range | Red Flags |
|--------|--------------|-----------|
| Current Ratio | 0.8 – 3.0 | < 0.5 or > 10 |
| Debt/Equity | 0.3 – 2.5 | > 5.0 (non-financial) |
| Asset Turnover | 0.3 – 1.5 | < 0.1 or > 5 |
| Equity Multiplier | 1.5 – 5.0 | > 20 |

### Cash Flow — Realistic Patterns

- Operating CF should be positive for healthy companies (70% of profitable companies)
- Investing CF is almost always negative (capex and acquisitions)
- Financing CF: positive = raising capital; negative = buybacks + dividends
- FCF = Operating CF − Capex; should be positive for mature companies

---

## 6. Data Generation Script Architecture

The generator (`raw_data/generate_test_data.py`) follows this structure:

```
generate_test_data.py
├── CompanyUniverse         — generates master company pool
├── YearOverYearEngine      — applies churn and growth rules
├── MacroOverlay            — applies sector-year macro trends
├── FinancialModelEngine    — generates correlated financial figures
│   ├── IncomeStatementGen  — revenue → gross_profit → EBITDA → net_income
│   ├── BalanceSheetGen     — assets, liabilities, equity (must balance)
│   └── CashFlowGen         — three sections, must tie to BS cash change
├── ErrorInjector           — injects controlled data quality issues
│   ├── NullInjector
│   ├── FormatCorruptor     — brackets, currency symbols, comma numbers
│   ├── RangeViolator       — intentional out-of-range values
│   └── DuplicateInjector   — adds duplicate rows
└── SupplierWriter          — formats and writes output per supplier
    ├── CsvWriter
    ├── XmlWriter
    ├── XlsxWriter
    ├── PdfWriter           — uses reportlab or fpdf2
    └── ImageWriter         — renders table to JPEG using Pillow
```

### Key Correlations to Maintain

1. **Revenue cascade**: `gross_profit = revenue × gross_margin_rate`, `EBITDA ≈ gross_profit − SGA`, `net_income ≈ EBITDA − D&A − interest − tax`
2. **Balance sheet identity**: `total_assets = total_liabilities + total_equity` (within 1 rounding unit, except for injected errors)
3. **Cash flow tie**: `ending_cash = beginning_cash + ops_CF + inv_CF + fin_CF`
4. **Ratio consistency**: `ROE = net_income / equity × 100`, `current_ratio = current_assets / current_liabilities`
5. **Market cap realism**: `P/E ratio = market_cap / net_income` should be 10–40× for profitable companies

---

## 7. Validation / Transformation Coverage per Supplier

The table below maps which `data_combinations.xlsx` rules are exercised in each supplier's data:

| Rule Category | QuantFeed | NorthstarData | EuroMetrics | AsiaLink | PremiumFundamentals | EmergingEdge | AlphaReports | SnapshotDB |
|---------------|-----------|---------------|-------------|----------|---------------------|--------------|--------------|-----------|
| NULL checks | ● | ● | ● | ● | ● | ● | ● | ● |
| Data type errors | ● | ● | | ● | ● | ● | ● | ● |
| Range violations | ● | | | ● | ● | | ● | |
| Cross-field checks | ● | ● | ● | ● | ● | ● | ● | |
| Duplicate records | ● | | | ● | | ● | ● | |
| Format/encoding | ● | | ● | ● | | ● | | ● |
| Business logic | ● | ● | ● | | ● | | | |
| Completeness | | ● | ● | | ● | ● | ● | ● |
| Currency transform | ● | ● | ● | ● | | ● | | ● |
| Unit normalization | ● | | | ● | ● | | | |
| Date normalization | | ● | ● | ● | | ● | | |
| Text cleaning | | ● | ● | ● | ● | ● | | ● |
| Derived fields | ● | ● | ● | | ● | ● | ● | |
| Name mapping (AI) | | | | ● | | | | ● |

---

## 8. Next Steps

1. **Review this plan** — confirm supplier designs, volumes, and error rates match your testing goals
2. **Review enhanced `data_combinations.xlsx`** — validations and transformations that will be referenced during generation
3. **Run `generate_test_data.py`** — script will produce all 47 files into `raw_data/generated/`
4. **Register suppliers in system** — create supplier records in File Manager for all 8 suppliers
5. **Upload files** — use the Ingest Data Batch UI to upload each year's file per supplier
6. **Run AI rule mapping** — use Multi-Agent Module to auto-map fields for AsiaLink (XML) and SnapshotDB (JPEG) which have non-standard naming
7. **Verify pipeline** — process each batch and compare actual error counts to expected rates in Section 3

---

## 9. Dependencies

```
pip install pandas numpy openpyxl lxml reportlab fpdf2 Pillow faker
```

For SnapshotDB JPEG generation, `Pillow` renders a styled HTML-like table to image.
For AlphaReports PDF generation, `reportlab` creates multi-page tabular PDFs.
