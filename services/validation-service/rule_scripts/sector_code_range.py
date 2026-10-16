def process(*args):
    try:
        sector_code=args[0]
        valid= isinstance(sector_code,(int,float)) and 1<=int(sector_code)<=99
    except Exception:
        valid=False
    return {"valid":valid,"description":"sector_code must be between 1 and 99"}