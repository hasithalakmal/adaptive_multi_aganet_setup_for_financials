import math

def process(*args):
    lt_b, dtl, otc, total = args
    calc = lt_b + dtl + otc
    tol = max(0.01, 0.0001 * abs(total))
    valid = math.isclose(calc, total, rel_tol=0.0001, abs_tol=tol)
    desc = f'Sum: {calc}, Total: {total}'
    return {'valid': valid, 'description': desc}
