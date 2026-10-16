def process(*args):
    sector = args[0]
    valid = bool(sector and sector.strip())
    desc = "Sector is non-empty" if valid else "Sector is empty"
    return {"valid":valid,"description":desc}
