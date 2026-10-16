def process(*args):
    sector_code=args[0]
    try:
        val=int(sector_code)
        valid=1<=val<=999
    except Exception:
        valid=False
    return{"valid":valid,"description":"Sector code must be between 1 and 999"}
