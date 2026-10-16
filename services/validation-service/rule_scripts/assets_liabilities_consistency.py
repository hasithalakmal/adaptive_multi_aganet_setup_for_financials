def process(*args):
    t_assets, i_assets, tgr_assets, c_assets, t_liab, lt_debt, st_debt, c_liab = args
    ok_assets = abs(t_assets - (i_assets + tgr_assets + c_assets)) < 1e-6
    ok_liab = abs(t_liab - (lt_debt + st_debt + c_liab)) < 1e-6
    valid = ok_assets and ok_liab
    desc = 'Assets and liabilities consistent' if valid else 'Inconsistency detected'
    return {'valid': valid, 'description': desc}
