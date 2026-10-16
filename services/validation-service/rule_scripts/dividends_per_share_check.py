def process(*args):
    dps, eps = args
    try:
        dps_val=float(dps)
        eps_val=float(eps)
        valid=dps_val<=eps_val
    except Exception:
        valid=False
    desc="Dividends per share <= EPS basic" if valid else "Dividends per share exceeds EPS basic"
    return {"valid":valid,"description":desc}