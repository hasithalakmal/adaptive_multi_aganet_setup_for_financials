def process(*args):
    cogs, rev = args
    try:
        cogs_val=float(cogs)
        rev_val=float(rev)
    except Exception:
        return {'valid':False,'description':'non‑numeric values'}
    if cogs_val>rev_val:
        return {'valid':False,'description':'COGS exceeds revenue'}
    return {'valid':True,'description':'valid'}