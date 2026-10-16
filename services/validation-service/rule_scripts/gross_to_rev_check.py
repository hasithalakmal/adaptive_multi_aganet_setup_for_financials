import pandas as pd

def process(*args):
    grossp, rev = args
    try:
        g = float(grossp)
        r = float(rev)
        valid = g <= r
        desc = 'Gross profit exceeds revenue' if not valid else ''
    except Exception:
        valid = False
        desc = 'Invalid numeric values'
    return {"valid": valid, "description": desc}