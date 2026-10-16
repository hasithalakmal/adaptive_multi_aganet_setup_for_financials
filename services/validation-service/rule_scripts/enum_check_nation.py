def process(*args):
    # args: nation
    nation = args[0] if args else None
    # small representative set of ISO country codes
    valid_codes = {'US','CA','GB','FR','DE','JP','AU','CN','IN','BR'}
    if not isinstance(nation, str):
        return {"valid": False, "description": "Nation must be a string"}
    nation = nation.upper().strip()
    if nation in valid_codes:
        return {"valid": True, "description": "Valid nation code"}
    return {"valid": False, "description": f"'{nation}' is not a recognized country code"}