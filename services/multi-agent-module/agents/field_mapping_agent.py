"""
FieldMappingAgent — maps supplier CSV column names to gold zone field names.
Output: list of field mapping dicts ready to insert into supplier_field_mapping.
"""
import json
from llm_clients.base_client import BaseLLMClient, LLMResponse
from agents.utils import complete_json

GOLD_ZONE_SCHEMA = """
Gold zone tables and their fields:

companies: ticker, company_name, sector, sub_sector, country, exchange, currency, listing_status
income_statement: fiscal_year, revenue, cost_of_goods_sold, gross_profit, operating_expenses, operating_income, ebitda, ebit, interest_expense, pretax_income, tax_expense, net_income, eps_basic, eps_diluted, shares_outstanding, dividends_per_share, gross_margin_pct, ebitda_margin_pct, net_margin_pct
balance_sheet: fiscal_year, total_assets, current_assets, cash_and_equivalents, short_term_investments, accounts_receivable, inventory, non_current_assets, property_plant_equip, goodwill, intangible_assets, total_liabilities, current_liabilities, accounts_payable, short_term_debt, non_current_liabilities, long_term_debt, total_equity, common_stock, retained_earnings
cash_flow_statement: fiscal_year, operating_cash_flow, capital_expenditures, free_cash_flow, investing_cash_flow, financing_cash_flow, net_change_in_cash, depreciation_amortization
company_metrics: fiscal_year, market_cap, enterprise_value, pe_ratio, pb_ratio, ps_ratio, ev_ebitda, debt_to_equity, current_ratio, quick_ratio, return_on_equity, return_on_assets, return_on_invested_capital, revenue_growth_yoy, earnings_growth_yoy

Data types: DECIMAL for numeric financial fields, VARCHAR for text fields, INTEGER for year/count fields, DATE for date fields.
Unit note: if sample values appear to be in millions (e.g. 1200.5 means $1.2B), set unit_multiplier to 1000000.
If in thousands, set unit_multiplier to 1000. If already in full units or unclear, set unit_multiplier to 1.
"""

SYSTEM_PROMPT = f"""You are a financial data mapping expert.
Map supplier CSV columns to gold zone fields. Be concise.
Only map columns with a clear match. Skip unknowns.

{GOLD_ZONE_SCHEMA}

Return ONLY compact JSON (no whitespace):
{{"mappings":[{{"supplier_field":"col","gold_zone_table":"companies","gold_zone_field":"field","data_type":"VARCHAR","unit_multiplier":1}}]}}"""


class FieldMappingAgent:
    def __init__(self, llm: BaseLLMClient):
        self._llm = llm
        self.last_response: LLMResponse = None

    def run(self, schema: dict) -> dict:
        user_message = f"Map these supplier fields to gold zone fields:\n\n{json.dumps(schema, indent=2)}"
        try:
            resp, data = complete_json(self._llm, SYSTEM_PROMPT, user_message)
            self.last_response = resp
            return data
        except ValueError as e:
            raise ValueError(f"FieldMappingAgent failed: {e}")
