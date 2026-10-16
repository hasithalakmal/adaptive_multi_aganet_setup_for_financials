def process(*args):
    sector = args[0] if args else None
    valid_sectors = {'Technology','Finance','Healthcare','Energy','Retail','Manufacturing','Education','Transportation','Construction','Agriculture'}
    is_valid = isinstance(sector, str) and sector in valid_sectors
    desc = 'Valid sector' if is_valid else f'Invalid sector: {sector}'
    return {"valid": is_valid, "description": desc}