def process(*args):
    country = args[0] if args else ""
    valid = isinstance(country, str) and len(country.strip()) > 0
    return {"valid": valid, "description": "Country is not empty" if valid else "Country is empty"}