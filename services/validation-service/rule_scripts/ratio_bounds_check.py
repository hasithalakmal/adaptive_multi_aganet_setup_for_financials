import sys

def process(*args):
    # args: gm, om, nm, roe, roa
    fields = ['gm','om','nm','roe','roa']
    for val, name in zip(args, fields):
        try:
            f = float(val)
        except Exception:
            return {'valid': False, 'description': f"{name} not numeric"}
        if not -1 <= f <= 1:
            return {'valid': False, 'description': f"{name} out of bounds"}
    return {'valid': True, 'description': 'All ratios within bounds'}