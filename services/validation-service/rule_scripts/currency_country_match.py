def process(*args):
    currency_reported, country = args
    mapping = {
        "US": "USD",
        "United States": "USD",
        "UK": "GBP",
        "United Kingdom": "GBP",
        "CA": "CAD",
        "Canada": "CAD",
        "EU": "EUR",
        "Germany": "EUR",
        "Japan": "JPY",
        "JP": "JPY",
    }
    expected = mapping.get(country)
    if not expected:
        return {"valid": False, "description": f"Unknown country '{country}'."}
    if currency_reported == expected:
        return {"valid": True, "description": "Currency matches country."}
    return {"valid": False, "description": f"Currency '{currency_reported}' does not match expected '{expected}' for country '{country}'."}