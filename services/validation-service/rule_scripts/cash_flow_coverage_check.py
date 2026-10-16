def process(*args):
    try:
        ocf, interest, principal = map(float, args)
        debt_service = interest + principal
        ok = ocf >= debt_service
        desc = 'Operating cash flow covers debt service' if ok else 'Insufficient operating cash flow'
        return {'valid': ok, 'description': desc}
    except Exception:
        return {'valid': False, 'description': 'Invalid input'}