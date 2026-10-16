def process(*args):
    sector = args[0] if args else None
    allowed = {'Technology','Finance','Healthcare','Energy','Retail','Manufacturing','Education','Transportation','Utilities','Telecom'}
    valid = isinstance(sector,str) and sector in allowed
    return {'valid': valid, 'description': 'Sector is allowed' if valid else 'Sector is not in the allowed list'}