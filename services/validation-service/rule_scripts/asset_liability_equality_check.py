def process(*args):
    if len(args)!=6:
        return {'valid':False,'description':'wrong number of args'}
    total_assets,intangible,tangible,current,total_liabilities,shareholders=args
    if any(v is None for v in args):
        return {'valid':False,'description':'null value'}
    try:
        tot_assets=float(total_assets)
        int_assets=float(intangible)
        tan_assets=float(tangible)
        cur_assets=float(current)
        tot_liab=float(total_liabilities)
        sh_eq=float(shareholders)
    except Exception:
        return {'valid':False,'description':'non-numeric value'}
    if abs(tot_assets-(int_assets+tan_assets+cur_assets))>1e-6:
        return {'valid':False,'description':'asset components mismatch'}
    if abs(tot_assets-(tot_liab+sh_eq))>1e-6:
        return {'valid':False,'description':'liabilities+equity mismatch'}
    return {'valid':True,'description':'all checks passed'}}