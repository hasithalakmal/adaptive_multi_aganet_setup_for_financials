def process(*args):
    company_name = args[0] if args else ''
    valid = isinstance(company_name, str) and len(company_name.strip()) >= 2
    return {"valid": valid, "description": f"Company name '{company_name}' is {'valid' if valid else 'too short (needs at least 2 characters)'}"}