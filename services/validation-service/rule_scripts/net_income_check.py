def process(*args):
    net, pre, tax = args
    try:
        valid = abs((pre - tax) - net) <= 1e-6
        desc = 'Net income matches pretax income minus tax expense' if valid else 'Net income does not match pretax income minus tax expense'
    except Exception as e:
        valid = False
        desc = f'Error during validation: {e}'
    return {'valid': valid, 'description': desc}
