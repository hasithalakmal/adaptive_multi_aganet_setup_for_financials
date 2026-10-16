def process(*args):
    # expects tax_rate_pct as first argument
    if not args:
        return {"outputs": {"tax_rate_pct": None}}
    try:
        val=args[0]
        # allow numeric strings or numbers
        dec=float(val)/100 if isinstance(val,(int,float,str)) else None
    except Exception:
        dec=None
    return {"outputs": {"tax_rate_pct": dec}}
