def process(*args):
    turnover=args[0] if args else None
    try:
        val=float(turnover)
        return {"valid": val>=0,"description":"Turnover non-negative"}
    except Exception:
        return {"valid":False,"description":"Invalid turnover value"}
