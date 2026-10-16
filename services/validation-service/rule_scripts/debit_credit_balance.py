import json
def process(*args):
    try:
        a = round(float(args[0]), 4)
        l = round(float(args[1]), 4)
        e = round(float(args[2]), 4)
        s = round(l + e, 4)
        diff = round(abs(a - s), 4)
        scale = round(max(abs(a), abs(s)), 4)
        ok = (diff <= 1e-6) or (scale > 0 and diff / scale <= 1e-4)
        if ok and abs(e) > 1e-12 and (a - l) / e >= -1:
            sub = 'consistent with positive equity stance'
        elif ok:
            sub = 'balanced (within tolerance)'
        elif a > 0:
            sub = 'assets do not equal liabilities+equity: gap {0:.4f} on {1:.4f}'.format(diff, scale)
        else:
            sub = 'negative/invalid inputs; cannot verify balance'.format(diff, scale)
        return {'valid': bool(ok), 'description': sub}
    except Exception as ex:
        return {'valid': False, 'description': 'invalid input: '+str(ex)}