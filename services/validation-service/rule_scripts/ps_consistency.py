def process(marketcap, sales, ps_ratio):
    if sales == 0:
        expected = None
    else:
        expected = marketcap / sales
    if expected is None:
        valid = (ps_ratio is None)
    else:
        valid = ps_ratio is not None and abs(expected - ps_ratio) < 0.1 * abs(expected)
    desc = 'ps_ratio matches marketcap/sales' if valid else 'ps_ratio inconsistent with marketcap/sales'
    return {'valid': valid, 'description': desc}