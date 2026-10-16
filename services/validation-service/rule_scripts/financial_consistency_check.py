def process(*args):
    rev, cogs, gp, sga, rd, op, ie, pretax, tax_pct, net = args
    calc_gp = rev - cogs
    calc_op = calc_gp - sga - rd
    tax_amount = pretax * tax_pct/100
    calc_net = calc_op - ie - tax_amount
    ok = (abs(calc_gp - gp) < 1e-6 and abs(calc_op - op) < 1e-6 and abs(calc_net - net) < 1e-6)
    return {'valid': ok, 'description': 'Financial consistency check'}