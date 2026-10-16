def process(*args):
    total_equity, total_assets = args
    valid = True
    desc = ''
    if total_equity < 0 or total_assets < 0:
        valid = False
        desc = 'Negative value'
    elif total_equity > total_assets:
        valid = False
        desc = 'Equity exceeds assets'
    else:
        desc = 'Valid'
    return {'valid': valid, 'description': desc}