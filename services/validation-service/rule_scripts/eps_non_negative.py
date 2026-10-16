import math

def process(*args):
    eps = args[0]
    valid = isinstance(eps, (int, float)) and not math.isnan(eps) and not math.isinf(eps)
    desc = 'Valid: numeric and finite' if valid else 'Invalid: missing or non-numeric'
    return {'valid': valid, 'description': desc}