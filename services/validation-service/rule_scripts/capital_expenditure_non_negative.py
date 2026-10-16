def process(*args):
    cap_ex= args[0]
    try:
        val=float(cap_ex)
        return {'valid': val>=0, 'description': ''}
    except Exception:
        return {'valid': False, 'description': 'not a number'}