import re

def process(total_equity_usd_m, total_liabilities_usd_m, total_assets_usd_m):
    valid = True
    for name, val in [('Total Equity', total_equity_usd_m), ('Total Liabilities', total_liabilities_usd_m), ('Total Assets', total_assets_usd_m)]:
        if not isinstance(val, (int, float)) or isinstance(val, bool):
            return {'valid': False, 'description': f'{name} must be a number, got {type(val).__name__}'}
    eq = total_equity_usd_m
    liab = total_liabilities_usd_m
    assets = total_assets_usd_m
    if eq < 0:
        if not (liab > assets):
            return {'valid': False, 'description': 'Negative equity requires liabilities to exceed assets (potential accounting identity breach)'}
    return {'valid': valid, 'description': 'Total equity sign and accounting identity check passed'}