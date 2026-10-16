def process(*args):
    rev,grossp,opinc,netinc,ebitda=args[:5]
    checks=[('gross profit <= revenue',grossp<=rev),
            ('operating income <= gross profit',opinc<=grossp),
            ('net income <= operating income',netinc<=opinc),
            ('EBITDA >= operating income',ebitda>=opinc)]
    invalid=[msg for msg,val in checks if not val]
    if invalid:
        return {'valid':False,'description':'; '.join(invalid)}
    return {'valid':True,'description':'All ratios consistent'}