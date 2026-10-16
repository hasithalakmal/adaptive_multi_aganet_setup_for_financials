def process(*args):
    try:
        marketcap=args[0]
        valid= isinstance(marketcap,(int,float)) and marketcap>0
        desc='positive' if valid else 'non‑positive or invalid type'
    except Exception:
        valid=False; desc='error reading input'
    return {'valid':valid,'description':desc}