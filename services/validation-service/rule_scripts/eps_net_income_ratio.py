def process(*args):
    net_income, shares, eps_basic, eps_diluted = args
    try:
        ratio = float(net_income)/float(shares)
        valid = abs(float(eps_basic)-ratio)<1e-6 and abs(float(eps_diluted)-ratio)<1e-6
    except Exception:
        valid=False
    return {'valid':valid,'description':"EPS equals Net Income divided by Shares Outstanding"}
