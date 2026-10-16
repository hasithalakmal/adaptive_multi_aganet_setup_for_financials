def process(*args):
    try:
        ebitda=float(args[0]); netincome=float(args[1])
    except Exception:
        return {'valid':False,'description':'non‑numeric inputs'}
    valid=ebitda>=netincome
    desc='EBITDA >= Net Income' if valid else 'EBITDA < Net Income'
    return {'valid':valid,'description':desc}
