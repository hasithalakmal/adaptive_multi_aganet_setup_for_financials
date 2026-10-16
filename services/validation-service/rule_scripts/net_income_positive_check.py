def process(*args):
    net_income, revenue, gross_profit, eps = args
    invalid = net_income < 0 and revenue > 0 and gross_profit > 0 and eps > 0
    return {"valid": not invalid, "description": "net_income_m_usd must be non‑negative when revenue, gross profit, and EPS are positive" if invalid else "ok"}