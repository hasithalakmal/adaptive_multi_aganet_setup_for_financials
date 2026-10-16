def process(*args):
    sector = args[0] if args else None
    allowed = {"Technology","Healthcare","Finance","Energy","Retail"}
    valid = isinstance(sector,str) and sector in allowed
    return {"valid":valid,"description":f"Sector {'is' if valid else 'is not'} in allowed list"}