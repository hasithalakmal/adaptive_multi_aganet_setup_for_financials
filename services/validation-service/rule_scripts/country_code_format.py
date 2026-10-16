def process(country):
    valid = isinstance(country, str) and len(country) == 2 and country.isalpha() and country[0].isupper() and country[1].islower()
    description = f"Country code '{country}' is valid ISO 3166-1 alpha-2" if valid else f"Country code '{country}' is not a valid ISO 3166-1 alpha-2 code"
    return {"valid": valid, "description": description}