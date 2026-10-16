def process(*args):
    gm, om, nm = args
    msgs = []
    for name, val in [('gm', gm), ('om', om), ('nm', nm)]:
        if not (0 <= val <= 100):
            msgs.append(f'{name}={val}')
    if msgs:
        return {'valid': False, 'description': 'Out of range: ' + ', '.join(msgs)}
    return {'valid': True, 'description': 'All margins within 0-100'}