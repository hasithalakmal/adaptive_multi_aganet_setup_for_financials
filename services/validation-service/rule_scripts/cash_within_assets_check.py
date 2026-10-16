def process(*args):
    cash, assets = args
    try:
        cash_val=float(cash)
        assets_val=float(assets)
        valid=cash_val<=assets_val
        desc='cash <= assets' if valid else 'cash > assets'
    except Exception:
        valid=False
        desc='invalid numeric input'
    return {'valid':valid,'description':desc}