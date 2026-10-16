def process(cash_usd_m, operating_cf_usd_m, investing_cf_usd_m, financing_cf_usd_m):
    try:
        sum_cf = float(operating_cf_usd_m) + float(investing_cf_usd_m) + float(financing_cf_usd_m)
        diff = abs(float(cash_usd_m) - sum_cf)
        valid = diff < 1e-6
        desc = 'Cash change matches sum of CFs' if valid else f'Expected {sum_cf}, got {cash_usd_m}'
    except Exception as e:
        valid = False
        desc = str(e)
    return {'valid': valid, 'description': desc}
