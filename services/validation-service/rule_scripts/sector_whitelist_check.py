def process(*args):
    sector = args[0] if args else None
    valid_sectors = {'Technology','Healthcare','Finance','Energy','Retail','Manufacturing','Utilities','Transportation','Real Estate','Telecom'}
    if isinstance(sector, str) and sector in valid_sectors:
        return {"valid": True, "description": "Sector is whitelisted."}
    return {"valid": False, "description": f"Sector '{sector}' is not in the allowed list."}