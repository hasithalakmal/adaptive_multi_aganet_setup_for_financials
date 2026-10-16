def process(country):
    if not isinstance(country, str) or not country.strip():
        return {"valid": False, "description": "Country must be a non-empty string"}
    c = country.strip()
    # Check ISO 3166-1 alpha-2 (2 chars, A-Z)
    if len(c) == 2 and c.isalpha() and c.isupper():
        return {"valid": True, "description": "Valid ISO alpha-2 code"}
    # Check ISO 3166-1 alpha-3 (3 chars, A-Z)
    if len(c) == 3 and c.isalpha() and c.isupper():
        return {"valid": True, "description": "Valid ISO alpha-3 code"}
    # Check common country names (small heuristic set)
    common = {"united states", "united kingdom", "britain", "canada", "australia", "new zealand", "germany", "france", "japan", "china", "india", "brazil", "mexico", "spain", "italy", "russia", "south africa", "sweden", "norway", "denmark", "finland", "netherlands", "belgium", "austria", "switzerland", "ireland", "portugal", "greece", "poland", "czech republic", "hungary", "romania", "bulgaria", "turkey", "israel", "saudi arabia", "united arab emirates", "indonesia", "thailand", "vietnam", "singapore", "malaysia", "philippines", "mali", "nigeria", "kenya", "egypt", "argentina", "chile", "peru", "colombia", "korea"}
    if c.lower() in common:
        return {"valid": True, "description": "Recognized common country name"}
    return {"valid": False, "description": f"Unrecognized country: {c}"}