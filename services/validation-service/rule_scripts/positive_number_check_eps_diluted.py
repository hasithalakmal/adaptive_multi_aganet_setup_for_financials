def process(*args):
    eps_diluted=args[0]
    try:
        val=float(eps_diluted)
    except Exception:
        return {'valid':False,'description':'eps_diluted is not a number'}
    return {'valid':val>0,'description':'positive' if val>0 else 'non‑positive'}