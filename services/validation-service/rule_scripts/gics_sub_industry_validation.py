def process(gics_sector, gics_sub_industry):
    valid = False
    description = "Invalid input data"
    if gics_sector and gics_sub_industry and isinstance(gics_sector, str) and isinstance(gics_sub_industry, str):
        clean_sector = gics_sector.strip().lower()
        clean_sub = gics_sub_industry.strip().lower()
        if clean_sector.isalpha() and clean_sub.isalpha():
            valid = True
            description = f"GICS sub-industry '{gics_sub_industry}' validated"
    return {"valid": valid, "description": description}
