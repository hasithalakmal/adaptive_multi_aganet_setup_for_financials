def process(gross_profit_m_usd, revenue_m_usd, cogs_m_usd):
    try:
        gp=float(gross_profit_m_usd)
        rev=float(revenue_m_usd)
        cogs=float(cogs_m_usd)
    except Exception:
        return {"valid":False,"description":"non numeric values"}
    diff=abs(gp-(rev-cogs))
    valid=diff<1e-6
    return {"valid":valid,"description":"\"Gross profit calculation\" check"}
