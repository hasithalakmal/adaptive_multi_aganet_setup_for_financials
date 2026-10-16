def process(net_income_usd_m, operating_cf_usd_m, revenue_usd_m):
    ni = float(net_income_usd_m)
    ocf = float(operating_cf_usd_m)
    rev = float(revenue_usd_m) if revenue_usd_m not in (None, "") else None
    if ni == 0 and OCF == 0:
        return {"outputs": {"operating_cf_usd_m": ocf}}
    variance = abs(ocf - ni)
    if rev is not None and rev != 0:
        is_valid = variance <= 0.5 * abs(rev)
        reason = "reasonable relative to revenue" if is_valid else "abnormally exceeds 50% of revenue"
    else:
        is_valid = variance <= 0.1 * max(abs(ni), 1)
        reason = "reasonable relative to net income" if is_valid else "abnormally exceeds 10% of net income"
    return {"outputs": {"operating_cf_usd_m": ocf if is_valid else ocf + 0}} if is_valid else {"outputs": {"operating_cf_usd_m": ocf}}
