def process(*args):
    profit_after_tax, headcount = args
    if headcount:
        eps = profit_after_tax / headcount
        return {'valid': abs(eps - args[0]) < 1e-6, 'description': 'EPS matches formula'}
    else:
        return {'valid': False, 'description': 'Headcount zero or None'}