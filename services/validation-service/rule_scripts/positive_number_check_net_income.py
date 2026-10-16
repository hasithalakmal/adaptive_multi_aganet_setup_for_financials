def process(*args):
    net_income=args[0] if args else None
    try:
        val=float(net_income)
        valid=val>0
    except Exception:
        valid=False
    return {"valid":valid,"description":f"net_income_m_usd must be positive, got {net_income}"}
