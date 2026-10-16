def process(*args):
    sub = args[0] if args else None
    valid_set = {'Agriculture', 'Manufacturing', 'Retail', 'Technology', 'Healthcare', 'Finance', 'Energy', 'Education', 'Transportation', 'Construction'}
    if isinstance(sub, str) and sub in valid_set:
        return {"valid": True, "description": "Sub-sector is recognized."}
    return {"valid": False, "description": f"Sub-sector '{sub}' is not in the allowed list."}