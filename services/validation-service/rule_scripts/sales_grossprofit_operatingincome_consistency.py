def process(*args):
    try:
        sales, grossprofit, operatingincome = map(float, args)
    except Exception:
        return {'valid': False, 'description': 'Invalid input types'}
    ok = sales >= grossprofit and sales >= operatingincome
    return {'valid': ok, 'description': 'Consistent' if ok else 'Inconsistent'}