def process(*args):
    eps_basic, shares, net = args
    try:
        val = eps_basic * shares
        ok = abs(val - net) < 1e-6
    except Exception:
        ok = False
    return {'valid': ok, 'description': ''}