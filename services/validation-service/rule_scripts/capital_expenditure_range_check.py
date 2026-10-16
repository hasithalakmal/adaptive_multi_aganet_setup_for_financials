import pandas as pd
def process(*args):
    if len(args[0]) < 1 or len(args[0]) > 10:
        return {'valid': False, 'description': 'Value out of range'}
    try:
        float(args[0])
        return {'valid': True, 'description': ''}
    except ValueError:
        return {'valid': False, 'description': 'Invalid numeric value'}