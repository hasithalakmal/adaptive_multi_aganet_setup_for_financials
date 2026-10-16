def process(country_iso):
    if not isinstance(country_iso, str):
        return {"valid": False, "description": "Not a string"}
    code = country_iso.strip()
    if len(code) != 3 or not code.isalpha():
        return {"valid": False, "description": "Invalid format"}
    # Heuristic: valid ISO codes start with an uppercase letter
    if not code[0].isupper():
        return {"valid": False, "description": "Must start with uppercase"}
    return {"valid": True, "description": f"Valid ISO code: {code}"}