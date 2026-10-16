def process(*args):
    fields = ['gm','om','nm','roe','roa']
    out = {}
    for name, val in zip(fields, args):
        try:
            out[name] = float(val)/100 if val is not None else None
        except Exception:
            out[name] = val
    return {'outputs': out}