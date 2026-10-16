def process(*args):
    fields=['market_cap_b_usd','revenue_m_usd','cogs_m_usd','gross_profit_m_usd','sga_m_usd','rd_expense_m_usd','operating_income_m_usd','ebitda_m_usd','interest_expense_m_usd','pretax_income_m_usd','net_income_m_usd','eps_basic','eps_diluted','dps','shares_basic_m','shares_diluted_m','total_assets_m_usd','current_assets_m_usd','inventory_m_usd','receivables_m_usd','cash_m_usd','total_liabilities_m_usd','current_liabilities_m_usd','longterm_debt_m_usd','shortterm_debt_m_usd','equity_m_usd','operating_cf_m_usd','investing_cf_m_usd','financing_cf_m_usd','capex_m_usd','fcf_m_usd','employees']
    for f,v in zip(fields,args):
        if v is None:continue
        try:
            if float(v)<0:
                return {'valid':False,'description':f"{f} has negative value {v}"}
        except Exception:
            return {'valid':False,'description':f"{f} is not numeric"}
    return {'valid':True,'description':'All monetary columns are non-negative'}