def process(*args):
    sector_code=args[0]
    try:
        val=int(sector_code)
        ok=1<=val<=99
    except Exception:
        ok=False
    return {"valid":ok,"description":"sector_code must be integer between 1 and 99"}