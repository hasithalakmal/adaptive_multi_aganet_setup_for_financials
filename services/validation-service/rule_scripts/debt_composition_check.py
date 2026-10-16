def process(*args):
    try:
        ltd, std, cl, tl = [float(x if x is not None else 0) for x in args]
        if tl < 0 or cl < 0 or ltd < 0 or std < 0:
            return {'valid': False, 'description': 'Negative values found'}
        total_debt = ltd + std
        total_liab = cl + (tl - cl)
        if total_debt <= total_liab:
            return {'valid': True, 'description': 'Total debt does not exceed total liabilities'}
        else:
            return {'valid': False, 'description': f'Total debt ({total_debt}) exceeds total liabilities ({total_liab})'}
    except (ValueError, TypeError):
        return {'valid': False, 'description': 'Invalid input format or non-numeric values'}