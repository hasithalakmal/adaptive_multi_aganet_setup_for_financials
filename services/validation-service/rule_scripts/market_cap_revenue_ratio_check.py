def process(*args):
    market_cap, revenue = args
    try:
        mc = float(market_cap)
        rev = float(revenue)
    except Exception:
        return {'valid':False,'description':'market_cap or revenue not numeric'}
    if mc < rev:
        return {'valid':False,'description':f'Market cap {mc} less than revenue {rev}'}
    return {'valid':True,'description':'Market cap >= revenue'}