# Financial Pipeline Test Dataset
## ESU Adaptive Multi-Agent Financial Data Pipeline — Research Dataset Documentation

---

## 1. Purpose

This dataset was designed to evaluate the ESU Adaptive Multi-Agent Financial Data Pipeline — a proof-of-concept system that ingests heterogeneous financial data from multiple suppliers, applies AI-assisted rule discovery, and normalises records into a unified gold-zone data store.

The dataset simulates the real-world challenge faced by financial data aggregators: **eight different data vendors each provide the same underlying financial reality (company performance) through completely different formats, structures, naming conventions, data quality levels, and coverage universes.** The pipeline's job is to ingest all eight and produce a single clean, normalised output.

---

## 2. Data Source Transparency

The dataset is **fully synthetic** — no real company financial figures are used. However, the design is grounded in publicly available reference material to ensure realism. The table below documents exactly what is real and what is generated:

| Component | Origin | Source |
|-----------|--------|--------|
| Financial statement structure (P&L, BS, CF) | Real-world accounting standards | IFRS / US GAAP |
| Sector gross margin profiles | Published industry benchmarks | NYU Damodaran Margins by Sector (public) |
| Sector P/E ratio ranges | Published market data | NYU Damodaran PE Ratios (public) |
| Year-over-year macro events (COVID, energy, AI) | Historical public record | IMF World Economic Outlook reports |
| Country/currency assignments | ISO standards | ISO 3166-1 (countries), ISO 4217 (currencies) |
| Sector taxonomy | Published standard | GICS (Global Industry Classification Standard) by MSCI/S&P |
| SIC codes (used by EuroMetrics supplier) | Public domain | SEC EDGAR SIC code list |
| Sample file structure | Kaggle public dataset | S&P 500 Financial Statements dataset (Kaggle) |
| Company names | Fully synthetic | Procedurally generated — no real companies |
| Ticker symbols | Fully synthetic | Procedurally generated — no real tickers |
| All financial figures (revenue, profit, assets, etc.) | Fully synthetic | Statistically modelled (see Section 5) |
| Data quality errors | Injected synthetically | Designed from real-world data pipeline experience |

> **No proprietary data, licensed data, or real company financial records are included in this dataset. All company names and ticker symbols are fictitious. Any resemblance to real companies is coincidental.**

---

## 3. Reference: Sector Financial Profiles

The financial figures in each synthetic company are generated using sector-specific parameter ranges drawn from publicly documented industry benchmarks. The key source is Aswath Damodaran's annual dataset published at NYU Stern (https://pages.stern.nyu.edu/~adamodar/), which is freely available and widely cited in academic and professional finance.

| Sector | Gross Margin Range | EBITDA Margin Range | Net Margin Range | P/E Range |
|--------|--------------------|---------------------|-----------------|-----------|
| IT / Technology | 50–75% | 22–40% | 14–28% | 22–45× |
| Financials | 55–80% | 28–48% | 18–32% | 10–18× |
| Healthcare | 48–72% | 16–34% | 9–22% | 16–35× |
| Energy | 20–48% | 12–32% | 4–18% | 8–20× |
| Consumer Discretionary | 28–48% | 8–20% | 3–12% | 15–32× |
| Consumer Staples | 28–46% | 11–22% | 5–15% | 18–28× |
| Industrials | 22–40% | 9–20% | 4–14% | 12–26× |
| Materials | 18–38% | 10–26% | 4–16% | 10–22× |
| Utilities | 30–55% | 28–48% | 8–18% | 14–22× |
| Real Estate | 45–68% | 35–58% | 10–28% | 16–38× |
| Communication Services | 40–65% | 20–40% | 10–26% | 16–36× |

---

## 4. Reference: Macro-Economic Overlays by Year

Each year's data incorporates sector-level revenue multipliers reflecting documented macroeconomic conditions. These are approximations of known events, not precise replication of any specific index.

| Year | Key Theme | Sector Tailwinds | Sector Headwinds |
|------|-----------|-----------------|-----------------|
| 2017 | Late cycle growth | IT (+12%), Energy (+8%) | — |
| 2018 | Tech boom, rate rises | IT (+15%), Financials (+8%), Energy (+12%) | Utilities (–5%), Real Estate (–8%) |
| 2019 | Trade war, late cycle | IT (+18%), Healthcare (+10%) | Industrials (–4%), Energy (–8%) |
| 2020 | COVID-19 shock + tech surge | IT (+22%), Healthcare (+15%) | Energy (–35%), Consumer Discretionary (–20%), Financials (–15%) |
| 2021 | Recovery boom | Energy (+45%), Financials (+18%), IT (+25%) | — |
| 2022 | Inflation + rate hikes | Energy (+38%), Materials (+15%) | IT (–12%), Real Estate (–20%), Communication (–18%) |
| 2023 | AI-led tech recovery | IT (+20%), Healthcare (+8%), Utilities (+5%) | Financials (–8%) |
| 2024 | Soft landing | IT (+15%), Utilities (+10%), Consumer Staples (+5%) | — |

*Source basis: IMF World Economic Outlook, Federal Reserve rate decisions, sector ETF performance data (publicly documented).*

---

## 5. Financial Modelling Methodology

All financial figures are generated using a **top-down cascade model** with correlated metrics, ensuring internal consistency. The approach follows standard financial statement relationships.

### 5.1 Income Statement Cascade

```
Step 1:  Base Revenue  =  tier_midpoint × sector_macro_multiplier × yoy_growth × noise(±15%)

Step 2:  Cost of Goods =  Revenue × (1 − gross_margin_rate)
         Gross Profit  =  Revenue − Cost of Goods

Step 3:  EBITDA        =  Revenue × ebitda_margin_rate
         D&A           =  EBITDA × uniform(5%, 15%)
         EBIT          =  EBITDA − D&A

Step 4:  Interest Exp  =  Total Debt × uniform(3%, 7%)
         Pretax Income =  EBIT − Interest Expense

Step 5:  Tax Expense   =  max(Pretax Income × uniform(15%, 30%), 0)
         Net Income    =  Pretax Income − Tax Expense
```

### 5.2 Balance Sheet (must satisfy Assets = Liabilities + Equity)

```
Total Assets      =  Revenue / asset_turnover_rate   [sector-specific]
Total Equity      =  Total Assets / equity_multiplier  [uniform 1.5–5.0×]
Total Liabilities =  Total Assets − Total Equity      [identity enforced]
Total Debt        =  Total Liabilities × uniform(40%, 80%)
Current Assets    =  Total Assets × uniform(30%, 60%)
Current Liabilities = Total Liabilities × uniform(30%, 60%)
Cash              =  Current Assets × uniform(15%, 45%)
```

### 5.3 Cash Flow Statement

```
Operating CF  =  Net Income + D&A + Δ Working Capital
Capex         =  Revenue × sector_capex_rate
Investing CF  =  −Capex  [−10× Capex for 2% of companies in acquisition years]
Financing CF  =  −(Dividends + Buybacks)   [net outflow for mature companies]
```

### 5.4 Derived Ratios

All ratios are computed from the generated primary figures — they are not independently randomised. This ensures cross-field consistency (e.g., ROE = Net Income / Equity × 100 will always match the generated net_income and equity values, except where errors are deliberately injected).

### 5.5 Market Capitalisation

```
For profitable companies (Net Income > 0):
    Market Cap = Net Income × PE_ratio    [PE drawn from sector range]

For loss-making companies (Net Income ≤ 0):
    Market Cap = Revenue × PS_ratio       [PS = uniform(0.3, 1.5)]
```

---

## 6. Company Universe

The synthetic company pool is tiered to reflect the real-world distribution of listed and unlisted companies by size:

| Tier | Count | Revenue Range (USD) | Representation |
|------|-------|--------------------|----|
| Mega-cap | 50 | $200B – $2T | Global blue-chips (AAPL, JPM scale) |
| Large-cap | 500 | $5B – $200B | S&P 500 / FTSE 100 scale |
| Mid-cap | 2,000 | $500M – $5B | Russell 1000 / MSCI World scale |
| Small-cap | 10,000 | $50M – $500M | Russell 2000 / regional listed |
| Micro-cap | 100,000 | $5M – $50M | OTC, regional exchanges |
| Nano / Private | ~1,000,000 | $0.5M – $5M | Private companies, EM markets |
| **Total pool** | **~1,112,550** | | |

Each company is assigned a procedurally generated ticker (3–5 uppercase letters), company name (adjective + noun + suffix pattern), sector, country, exchange, and fiscal year-end date. These assignments are stable across years — the same company always has the same ticker and sector.

### Year-over-Year Company Dynamics (applied per supplier)

Each annual file evolves from the previous year's company set:

| Rule | Rate | Detail |
|------|------|--------|
| Companies removed | 10% | Random, weighted toward smaller tiers (delisting, acquisition, bankruptcy) |
| New companies added | 10% of prior count | Drawn from unused master pool (IPOs, new coverage) |
| Strong growth survivors | 10% of remaining | Revenue ×1.2–2.5, margin expansion |
| Declining survivors | 20% of remaining | Revenue ×0.6–0.95, margin compression, net income may turn negative |
| Normal fluctuation | 70% of remaining | Revenue ×0.65–1.40 × sector macro multiplier |

---

## 7. Supplier Profiles

The dataset is delivered as eight independent supplier feeds, each modelling a different type of financial data vendor. The suppliers differ in format, coverage, field naming, data quality, currency handling, and statement type.

---

### Supplier 1 — QuantFeed Global *(CSV)*

**What this represents:** A large global financial data aggregator providing comprehensive fundamental data for all listed markets — similar in scope to Bloomberg Terminal data exports or FactSet bulk feeds.

**Coverage:** Global equities across all exchanges and all company sizes. The broadest coverage of any supplier.

**Statement types provided:** Full set — Income Statement, Balance Sheet, Cash Flow Statement, and computed ratios.

**Identifier type:** Ticker symbol (e.g., `AAPL`, `JPM`, `VOD`)

| Attribute | Detail |
|-----------|--------|
| File format | CSV |
| Record count | ~1,000,000 per year |
| Years covered | 2018 – 2024 (7 files) |
| Currency | All values normalised to USD millions |
| Fiscal year | Calendar year (December 31) for all companies |
| Number of fields | 35 |

**Key fields:**
`ticker, company_name, exchange, sector, sub_sector, country, currency_reported, fiscal_year, market_cap_usd_m, revenue_usd_m, cost_of_goods_usd_m, gross_profit_usd_m, operating_expenses_usd_m, ebitda_usd_m, ebit_usd_m, interest_expense_usd_m, pretax_income_usd_m, tax_expense_usd_m, net_income_usd_m, eps_basic, eps_diluted, shares_outstanding_m, dividends_per_share, total_assets_usd_m, current_assets_usd_m, total_liabilities_usd_m, current_liabilities_usd_m, total_equity_usd_m, total_debt_usd_m, cash_usd_m, operating_cf_usd_m, investing_cf_usd_m, financing_cf_usd_m, capex_usd_m, employees`

**Injected data quality issues (overall ~3% of rows):**
| Issue | Rate | Pipeline Rule Exercised |
|-------|------|------------------------|
| Scientific notation in numeric fields (`3.94e5`) | 0.5% | `scientific_notation_check`, `scientific_to_decimal` |
| Null market capitalisation | 1.0% | `missing_market_cap`, `null_in_mandatory_numeric` |
| Currency symbol in numeric field (`$394,328`) | 0.3% | `currency_symbol_contamination`, `remove_currency_symbols` |
| Comma-formatted number (`394,328`) | 0.3% | `comma_in_number`, `remove_commas_from_numbers` |
| Duplicate row (same company, same year, slightly different market cap) | 0.5% | `duplicate_company_year` |
| Balance sheet identity broken (assets ≠ liabilities + equity) | 0.4% | `equity_identity` |

---

### Supplier 2 — NorthstarData Analytics *(CSV)*

**What this represents:** A North American-focused data vendor providing income statement and valuation metrics only — similar to Compustat North America or S&P Capital IQ North American feeds. Notably omits balance sheet and cash flow data, reflecting a common real-world scenario where vendors specialise in certain statement types.

**Coverage:** US and Canadian listed equities only.

**Statement types provided:** Income Statement + Valuation Ratios only. No balance sheet or cash flow.

**Identifier type:** Ticker symbol

| Attribute | Detail |
|-----------|--------|
| File format | CSV |
| Record count | ~500,000 per year |
| Years covered | 2019 – 2024 (6 files) |
| Currency | USD (US companies) and CAD (Canadian companies, **not flagged**) |
| Fiscal year | Mixed — approximately 30% of companies have non-December fiscal year ends |
| Number of fields | 18 |

**Key fields:**
`Ticker, CompanyName, Sector, Country, ReportYear, FiscalYearEnd, Sales, GrossProfit, OperatingIncome, EBITDA, NetIncome, EPS, MarketCap, PE_Ratio, PB_Ratio, PS_Ratio, GrossMarginPct, NetMarginPct`

**Notable structural characteristics:**
- Uses `Sales` instead of `Revenue` — requires field name mapping
- Canadian company values are in CAD but appear alongside USD values without currency identification — a realistic heterogeneity challenge
- Non-December fiscal year ends create calendar alignment issues when joining with other suppliers

**Injected data quality issues (overall ~8% of rows):**
| Issue | Rate | Pipeline Rule Exercised |
|-------|------|------------------------|
| Bracket notation for negative values `(1234.5)` | 2.0% | `bracket_to_negative`, `negative_sign_format` |
| Percentage sign in margin fields `"25.3%"` | 1.5% | `remove_percentage_sign`, `decimal_format_check` |
| `"N/A"` placeholder for unavailable ratios | 2.0% | `normalize_null_representations` |
| `ReportYear` as text label `"FY2022"` | 1.0% | `fiscal_year_label` |
| CAD values mixed with USD (Canadian companies, no flag) | 1.5% | `currency_consistency`, `currency_conversion` |

---

### Supplier 3 — EuroMetrics Financial Data *(CSV)*

**What this represents:** A European market data vendor providing balance sheet and cash flow data for EU, UK, and Scandinavian companies. Modelled on providers like Bureau van Dijk (Orbis), DAFSA, or Refinitiv European fundamentals feeds.

**Coverage:** European equities — EU27 member states, United Kingdom, Switzerland, Norway, Sweden.

**Statement types provided:** Balance Sheet + Cash Flow Statement only. No income statement.

**Identifier type:** Company name only (no ticker). Reflects the reality that many European private company databases do not carry exchange tickers.

| Attribute | Detail |
|-----------|--------|
| File format | CSV |
| Record count | ~250,000 per year |
| Years covered | 2020 – 2024 (5 files) |
| Currency | Original local currency per company — **not converted to USD** |
| Fiscal year | Calendar year |
| Number of fields | 22 |

**Key fields:**
`organisation_name, sector_code, country_iso, reporting_currency, reporting_period, total_assets, intangible_assets, tangible_assets, current_assets, cash_and_equivalents, total_liabilities, long_term_debt, short_term_debt, current_liabilities, shareholders_equity, retained_earnings, minority_interest, cash_from_operations, cash_from_investments, cash_from_financing, net_change_in_cash, capital_expenditure`

**Notable structural characteristics:**
- `sector_code` uses **SIC 4-digit codes** (e.g., `2911`, `7372`) rather than GICS sector names — requires lookup table transformation
- `reporting_period` uses **European date format** `DD.MM.YYYY` (e.g., `31.12.2022`) — requires date normalisation
- Multiple currencies (EUR, GBP, CHF, SEK, NOK, DKK) within the same file — requires currency-aware conversion
- Uses `organisation_name` not `company_name` — field name mapping required

**Injected data quality issues (overall ~12% of rows):**
| Issue | Rate | Pipeline Rule Exercised |
|-------|------|------------------------|
| European date format (`31.12.2022`) | 100% (structural) | `european_date`, `date_format_iso` |
| SIC codes instead of GICS sector names | 100% (structural) | `sector_to_gics`, `sector_normalization` |
| Multi-currency without conversion | 100% (structural) | `currency_normalization`, `currency_conversion` |
| Balance sheet identity violated | 3.0% | `equity_identity` |
| Null `shareholders_equity` | 2.0% | `null_equity` |
| Special characters in company name (ü, ç, é, ñ) | 5.0% | `encoding_check`, `special_char_in_ticker` |

---

### Supplier 4 — AsiaLink Pacific Financials *(XML)*

**What this represents:** An Asia-Pacific regional data provider delivering income statement data via XML feed. Models the kind of data available from providers like Quick (Japan), Wind (China), or Thomson Reuters Datastream for APAC markets — where field naming conventions differ significantly from Western standards.

**Coverage:** Japan, China, South Korea, Australia, India, Singapore.

**Statement types provided:** Income Statement only — but using **entirely different field names** from all other suppliers (the primary AI agent mapping challenge).

**Identifier type:** Company name only (local market names, sometimes romanised from Japanese/Chinese/Korean).

| Attribute | Detail |
|-----------|--------|
| File format | XML |
| Record count | ~100,000 per year |
| Years covered | 2019 – 2024 (6 files) |
| Currency | Local currency per country — JPY (×150 vs USD), CNY (×7.3), KRW (×1350), AUD (÷1.5), INR (×83), SGD (×1.35) |
| Fiscal year | **Mixed** — Japan: March 31, Australia: June 30, others: December 31 |
| Number of fields | 16 |

**XML field names and their standard equivalents:**

| AsiaLink Field Name | Standard Equivalent |
|--------------------|--------------------|
| `turnover` | `revenue` |
| `cost_of_sales` | `cost_of_goods_sold` |
| `gross_earnings` | `gross_profit` |
| `selling_general_admin` | `operating_expenses` |
| `profit_before_interest_tax` | `ebit` |
| `finance_costs` | `interest_expense` |
| `profit_before_tax` | `pretax_income` |
| `tax_charge` | `tax_expense` |
| `profit_after_tax` | `net_income` |
| `basic_earnings_per_share` | `eps` |
| `headcount` | `employees` |
| `industry_classification` | `sector` |
| `nation` | `country` |
| `fiscal_year_end` | `fiscal_year` (date format) |

**Injected data quality issues (overall ~15% of rows):**
| Issue | Rate | Pipeline Rule Exercised |
|-------|------|------------------------|
| Field name mismatch (all fields) | 100% (structural) | AI Rule Mapper Agent — primary use case |
| Multi-currency, large scales (JPY ×150) | 100% (structural) | `currency_conversion`, `unit_millions_to_raw` |
| Fiscal year end varies by country | ~30% non-Dec | `fiscal_year_consistency` |
| `gross_earnings` > `turnover` (data entry error) | 0.5% | `revenue_gt_gross_profit` |
| Null `profit_after_tax` for loss-making companies | 2.0% | `null_in_mandatory_numeric` |
| Duplicate company entries | 1.0% | `duplicate_company_year` |

---

### Supplier 5 — PremiumFundamentals Pro *(XLSX)*

**What this represents:** A premium global data vendor with the most comprehensive field coverage — modelled on Bloomberg Terminal data exports, Refinitiv Eikon Excel Add-in exports, or FactSet bulk XLSX feeds. Includes extended metrics such as R&D expenditure, diluted share counts, and ESG scores.

**Coverage:** Global, all sizes including private company estimates.

**Statement types provided:** Full set — Income Statement, Balance Sheet, Cash Flow Statement, Extended Ratios, ESG score.

**Identifier type:** Ticker symbol

| Attribute | Detail |
|-----------|--------|
| File format | XLSX (Excel) |
| Record count | ~750,000 per year |
| Years covered | 2017 – 2024 (8 files) |
| Currency | All in USD (converted); original currency and FX rate included as separate columns |
| Fiscal year | Calendar year normalised |
| Number of fields | 42 |

**Key fields (42 total):**
`Ticker, Company, Exchange, GICS_Sector, GICS_Sub_Industry, Country, Currency_Original, FX_Rate_to_USD, Year, Market_Cap_B_USD, Revenue_M_USD, COGS_M_USD, Gross_Profit_M_USD, SGA_M_USD, RD_Expense_M_USD, Operating_Income_M_USD, EBITDA_M_USD, Interest_Expense_M_USD, PreTax_Income_M_USD, Tax_Rate_Pct, Net_Income_M_USD, EPS_Basic, EPS_Diluted, DPS, Shares_Basic_M, Shares_Diluted_M, Total_Assets_M_USD, Current_Assets_M_USD, Inventory_M_USD, Receivables_M_USD, Cash_M_USD, Total_Liabilities_M_USD, Current_Liabilities_M_USD, LongTerm_Debt_M_USD, ShortTerm_Debt_M_USD, Equity_M_USD, Operating_CF_M_USD, Investing_CF_M_USD, Financing_CF_M_USD, Capex_M_USD, FCF_M_USD, Employees, ESG_Score`

**Notable structural characteristics:**
- `Market_Cap_B_USD` — market cap in **billions** while all other monetary fields are in **millions** (a common real-world inconsistency in premium data terminals)
- `ESG_Score` — present as a numeric field but with text substitutes for companies not yet rated

**Injected data quality issues (overall ~5% of rows):**
| Issue | Rate | Pipeline Rule Exercised |
|-------|------|------------------------|
| `ESG_Score` as text `"Not Rated"` or `"N/R"` | 3.0% | `normalize_null_representations`, `decimal_format_check` |
| `Revenue_M_USD` in billions not millions (unit label error) | 0.5% | `unit_billions_to_raw`, `market_cap_vs_revenue` |
| `FCF_M_USD` inconsistent with `Operating_CF − Capex` | 1.0% | `free_cash_flow_check` |
| `Tax_Rate_Pct` > 100 (data error) | 0.5% | Range check |

---

### Supplier 6 — EmergingEdge Market Data *(XLSX)*

**What this represents:** An emerging markets specialist vendor covering Brazil, Mexico, India, Indonesia, South Africa, Turkey, and Egypt. Modelled on providers like EMIS (Emerging Markets Information Service) or regional data providers covering companies not well-served by global aggregators.

**Coverage:** Emerging market equities and large private companies across seven countries.

**Statement types provided:** Balance Sheet only — highly granular asset and liability breakdown.

**Identifier type:** Company name only (local legal names, often in ALL CAPS as per local registry convention).

| Attribute | Detail |
|-----------|--------|
| File format | XLSX (Excel) |
| Record count | ~50,000 per year |
| Years covered | 2020 – 2024 (5 files) |
| Currency | Local currency per country (BRL, MXN, INR, IDR, ZAR, TRY, EGP) — **not converted** |
| Fiscal year | Calendar year |
| Number of fields | 28 |

**Notable structural characteristics:**
- Turkish Lira (TRY) values are massively distorted by hyperinflation — 2024 values are ~10× larger than 2020 values purely due to currency debasement, not company growth
- All company names are in **ALL CAPS** as per local company registry convention
- Accented characters appear in company names (ã, ç, ñ, ş, ğ) reflecting local language usage

**Injected data quality issues (overall ~18% of rows):**
| Issue | Rate | Pipeline Rule Exercised |
|-------|------|------------------------|
| ALL CAPS company names | 15.0% (structural) | `titlecase_company` |
| Sub-line balance sheet items do not sum to total | 4.0% | `balance_sheet_completeness`, `equity_identity` |
| `reporting_year` as text `"2022 Annual"` | 2.0% | `fiscal_year_label` |
| Zero `total_equity` (state-owned enterprises) | 1.0% | `zero_where_not_expected`, `equity_negative_flag` |
| Accented characters in company name | 5.0% | `encoding_check` |

---

### Supplier 7 — AlphaReports Premium *(PDF)*

**What this represents:** A curated premium research provider delivering machine-readable PDF reports covering major index constituents — similar to the kind of tabular data found in Bloomberg Industry Reports, Morningstar Data Pages, or MSCI Factor Reports exported as PDFs.

**Coverage:** Curated selection of ~5,000 large-cap companies from S&P 500, FTSE 100, DAX 40, and CAC 40 equivalents.

**Statement types provided:** Income Statement + Valuation Ratios.

**Identifier type:** Ticker symbol

| Attribute | Detail |
|-----------|--------|
| File format | PDF (tabular, machine-readable) |
| Record count | ~5,000 per year |
| Years covered | 2020 – 2024 (5 files) |
| Currency | USD (all converted) |
| Fiscal year | Calendar year normalised |
| Number of fields | 20 |

**Why this is interesting for the pipeline:** PDF ingestion requires the PDF reader strategy to extract tabular data. The injected errors simulate realistic OCR and PDF-parsing artefacts.

**Injected data quality issues (overall ~6% of rows):**
| Issue | Rate | Pipeline Rule Exercised |
|-------|------|------------------------|
| Hyphen `"-"` used ambiguously for both zero and null | 2.0% | `normalize_null_representations` |
| Ratio already in decimal form (`0.253` instead of `25.3%`) | 1.5% | `percentage_decimal` |
| OCR character substitution (`0`→`O`, `1`→`l`) | 1.0% | `decimal_format_check`, `revenue_numeric` |
| Duplicate row from merged cell extraction | 0.5% | `duplicate_company_year` |
| Comma-formatted numbers (`1,234.5`) | 1.0% | `remove_commas_from_numbers` |

---

### Supplier 8 — SnapshotDB Image Feed *(JPEG)*

**What this represents:** A regional GCC (Gulf Cooperation Council) market data service that delivers data as photographed tables — representing the realistic scenario of data arriving from sources that do not have digital export capabilities. This is the extreme end of data heterogeneity: the pipeline's image reader must use OCR to extract the table.

**Coverage:** 40–80 companies from UAE, Saudi Arabia, and Kuwait — regional listed companies not covered by major global vendors.

**Statement types provided:** Mixed — whatever fields appear in the photographed table. Varies slightly from year to year as the source report changes its layout.

**Identifier type:** Company name only (mix of Arabic-romanised and English names)

| Attribute | Detail |
|-----------|--------|
| File format | JPEG (photograph of printed financial table) |
| Record count | 42–78 per year (growing as coverage expands) |
| Years covered | 2020 – 2024 (5 files) |
| Currency | AED, SAR, KWD — mixed within same file |
| Fiscal year | Calendar year |
| Number of fields | 12 (2020–2021), 14 (2022–2023), 16 (2024) |

**Why this is the hardest supplier for the pipeline:** Every challenge is amplified — OCR errors, small dataset, multi-currency, non-standard layout, and columns that change between years.

**Injected data quality issues (overall ~25% of rows):**
| Issue | Rate | Pipeline Rule Exercised |
|-------|------|------------------------|
| OCR misread (`0`→`O`, `5`→`S`, `1`→`l`) | 8.0% | `decimal_format_check`, `revenue_numeric` |
| Period/comma decimal ambiguity (`1,234` meaning `1.234`) | 4.0% | `comma_in_number` |
| Partially missing fields (table edge cut off) | 5.0% | `income_statement_completeness`, `missing_revenue` |
| Mixed currencies in same column | 3.0% | `currency_consistency` |
| Garbled company name from OCR | 6.0% | `encoding_check`, `company_name_length` |

---

## 8. Dataset Summary

| # | Supplier | Format | Records/Year | Years | Files | Total Rows | Identifiers | Statements |
|---|----------|--------|-------------|-------|-------|-----------|------------|-----------|
| 1 | QuantFeed Global | CSV | ~1,000,000 | 2018–2024 | 7 | ~7,100,000 | Ticker | Full |
| 2 | NorthstarData | CSV | ~500,000 | 2019–2024 | 6 | ~3,000,000 | Ticker | P&L + Ratios |
| 3 | EuroMetrics | CSV | ~250,000 | 2020–2024 | 5 | ~1,250,000 | Name | BS + CF |
| 4 | AsiaLink Pacific | XML | ~100,000 | 2019–2024 | 6 | ~600,000 | Name | P&L (renamed) |
| 5 | PremiumFundamentals | XLSX | ~750,000 | 2017–2024 | 8 | ~6,000,000 | Ticker | Full + ESG |
| 6 | EmergingEdge | XLSX | ~50,000 | 2020–2024 | 5 | ~250,000 | Name | BS only |
| 7 | AlphaReports | PDF | ~5,000 | 2020–2024 | 5 | ~25,000 | Ticker | P&L + Ratios |
| 8 | SnapshotDB | JPEG | 40–80 | 2020–2024 | 5 | ~305 | Name | Mixed |
| | **TOTAL** | | | | **47** | **~18.2M** | | |

---

## 9. Heterogeneity Dimensions Covered

This dataset deliberately exercises all major heterogeneity dimensions that a real-world financial data pipeline would encounter:

| Dimension | How it appears in the dataset |
|-----------|------------------------------|
| **File format** | CSV (×3), XLSX (×2), XML, PDF, JPEG |
| **Record volume** | 40 rows (SnapshotDB) → 1,000,000 rows (QuantFeed) |
| **Statement coverage** | P&L only, BS only, CF only, full combined — varies per supplier |
| **Field naming** | 5 different names for "revenue" across suppliers (`revenue`, `Sales`, `turnover`, `Total Revenue`, column varies) |
| **Company identifier** | Ticker (4 suppliers) vs company name (4 suppliers) |
| **Currency handling** | Pre-converted USD, local currency, multi-currency mixed, hyperinflationary currency |
| **Date formats** | `2022`, `31.12.2022`, `FY2022`, `2022-03-31` (fiscal year end) |
| **Numeric formats** | Plain, comma-formatted, bracket-negative, percentage-suffixed, scientific notation |
| **Sector taxonomy** | GICS names, SIC 4-digit codes, free-text descriptions |
| **Value units** | USD millions, USD billions, local currency full value |
| **Data quality** | 3%–25% error rates, different error types per supplier |
| **Temporal coverage** | 2017–2024, with different suppliers covering different sub-ranges |
| **Fiscal year alignment** | Calendar year, March year-end, June year-end mixed |

---

## 10. Validation and Transformation Rules Coverage

The `data_combinations.xlsx` file documents 100 validation rules and 60 transformation rules. The table below shows which rule categories are exercised by each supplier's data:

| Rule Category | QF | NS | EM | AL | PF | EE | AR | SD |
|---------------|----|----|----|----|----|----|----|-----|
| NULL / Missing checks | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ |
| Data type errors | ✓ | ✓ | | ✓ | ✓ | ✓ | ✓ | ✓ |
| Range / bounds violations | ✓ | | | ✓ | ✓ | | ✓ | |
| Cross-field derived checks | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | |
| Duplicate record detection | ✓ | | | ✓ | | ✓ | ✓ | |
| Format / encoding issues | ✓ | | ✓ | ✓ | | ✓ | | ✓ |
| Business logic rules | ✓ | ✓ | ✓ | | ✓ | | | |
| Completeness checks | | ✓ | ✓ | | ✓ | ✓ | ✓ | ✓ |
| Text cleaning transforms | | ✓ | ✓ | ✓ | ✓ | ✓ | | ✓ |
| Date normalisation | | ✓ | ✓ | ✓ | | ✓ | | |
| Numeric / unit normalisation | ✓ | | | ✓ | ✓ | | | |
| Currency conversion | ✓ | ✓ | ✓ | ✓ | | ✓ | | ✓ |
| Derived field generation | ✓ | ✓ | ✓ | | ✓ | ✓ | ✓ | |
| Field name mapping (AI agent) | | | | ✓ | | | | ✓ |

*QF=QuantFeed, NS=NorthstarData, EM=EuroMetrics, AL=AsiaLink, PF=PremiumFundamentals, EE=EmergingEdge, AR=AlphaReports, SD=SnapshotDB*

---

## 11. Reproducibility

All data is generated from a fixed random seed (`seed=42`) using the `generate_test_data.py` script. Re-running the script produces identical output files. The company universe is generated first and held constant — only financial values change year-over-year through the growth multiplier model.

```bash
cd adaptive_multi_agent_setup_for_financials
pip install pandas numpy openpyxl fpdf2 Pillow lxml
python3 raw_data/generate_test_data.py
```

Generated files are written to `raw_data/generated/<supplier_name>/`.

---

## 12. Limitations and Caveats

1. **No real company data**: All company names, tickers, and financial figures are synthetic. This dataset cannot be used to make any claims about real companies.

2. **Simplified financial correlations**: The financial cascade model captures first-order relationships between income statement, balance sheet, and cash flow. It does not model complex accounting items such as goodwill impairment, deferred revenue, stock-based compensation unwinding, or pension obligations.

3. **Currency conversion uses fixed annual rates**: Real-world data would use daily spot rates or period-average rates. The dataset uses simplified annual average FX rates that approximate historical levels.

4. **Macro overlays are approximations**: The sector-level revenue multipliers by year are directionally correct (IT outperformed in 2020, Energy in 2021) but are not calibrated to match any specific index return.

5. **PDF and JPEG are rendered approximations**: The PDF and JPEG files are programmatically generated tables, not actual scanned documents. They exercise the pipeline's file-reader strategies but do not replicate the full complexity of real OCR scenarios.

6. **Error injection is uniform within rates**: Real-world data quality issues tend to cluster (one bad source affects many rows consistently). The synthetic injection applies errors at uniform random rates, which is a simplification.

---

## 13. Intended Use

This dataset is intended for:
- **Pipeline testing**: Validating that all file readers, validation rules, and transformation rules function correctly across all 8 supplier types
- **AI agent evaluation**: Testing the Multi-Agent Module's ability to discover and map rules for AsiaLink (XML, renamed fields) and SnapshotDB (JPEG, OCR)
- **Scale testing**: Evaluating pipeline performance from 40-row image files to 1-million-row CSV files
- **Heterogeneity benchmarking**: Demonstrating the breadth of real-world data ingestion challenges in a controlled, reproducible way
- **Academic / research presentation**: Explaining the data pipeline problem space without relying on proprietary or licensed financial data

---

*Dataset generated by `raw_data/generate_test_data.py` · Methodology documented in `raw_data/TEST_DATA_PLAN.md` · Validation/transformation catalogue in `raw_data/data_combinations.xlsx`*
