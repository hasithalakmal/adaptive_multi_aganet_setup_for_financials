def process(*args):
    operating_cf, net_income = args
    if net_income:
        threshold = abs(net_income) * 0.5
    else:
        threshold = 5000
    valid = abs(operating_cf - net_income) <= threshold
    return {'valid': valid, 'description': '' if valid else 'Operating cash flow deviates too much from net income'}