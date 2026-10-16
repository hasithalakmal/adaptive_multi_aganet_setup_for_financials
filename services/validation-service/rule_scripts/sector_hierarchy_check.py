def process(sector, sub_sector):
    if not sector or not sub_sector:
        return {"valid": False, "description": "Both sector and sub_sector are required."}
    gics_sectors = {"1", "2", "3", "4", "5", "6", "7", "8", "9", "10", "11", "12"}
    if sector not in gics_sectors:
        return {"valid": False, "description": f"Sector '{sector}' is not a valid GICS sector code."}
    return {"valid": True, "description": f"Sub_sector '{sub_sector}' corresponds to valid sector '{sector}' in GICS classification."}