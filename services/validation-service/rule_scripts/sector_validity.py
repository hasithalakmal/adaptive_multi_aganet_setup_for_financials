def process(sector):
    valid_sectors = {
        'tech', 'technology', 'finance', 'healthcare', 'energy', 'retail',
        'manufacturing', 'real_estate', 'transportation', 'education'
    }
    s = str(sector).lower().strip()
    is_valid = s in valid_sectors
    desc = f"Sector '{s}' is {'valid' if is_valid else 'not recognized'}"
    return {"valid": is_valid, "description": desc}