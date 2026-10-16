def process(*args):
    opinc, netinc = args
    valid = False
    if isinstance(opinc, (int, float)) and isinstance(netinc, (int, float)):
        valid = opinc >= 0 and netinc >= 0 and netinc <= opinc
    return {"valid": valid, "description": "Net income exceeds operating income or negative values" if not valid else ""}
