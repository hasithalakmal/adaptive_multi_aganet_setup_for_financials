def process(*args):
    pe=args[0] if args else None
    try:
        # treat None or empty string as not present -> valid
        if pe is None or pe=='':
            return {"valid":True,"description":"PE not provided"}
        # pandas NaN check without importing pandas
        if hasattr(pe,'__float__'):
            val=float(pe)
        else:
            val=float(str(pe).strip())
        if val>=0:
            return {"valid":True,"description":"PE is non‑negative"}
        else:
            return {"valid":False,"description":"PE is negative"}
    except Exception:
        # if cannot parse, assume not present -> valid
        return {"valid":True,"description":"PE not a numeric value"}
