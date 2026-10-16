def process(*args):
    rates = {'USD': 1, 'EUR': 1.1, 'GBP': 1.3, 'JPY': 0.0067, 'CHF': 1.14, 'CAD': 0.74, 'AUD': 0.66, 'CNY': 0.14, 'INR': 0.012, 'BRL': 0.18}
    if not args: return {'outputs': {}}
    ccy, ta, tl, se = args
    if not ccy: return {'outputs': {}}
    rate = rates.get(ccy.upper(), 1.0)
    def conv(v): return round(v * rate, 2) if isinstance(v, (int, float)) else v
    return {'outputs': {'total_assets_usd': conv(ta), 'total_liabilities_usd': conv(tl), 'shareholders_equity_usd': conv(se)}}