def process(sub_sector):
    is_valid = bool(sub_sector and str(sub_sector).strip())
    desc = "sub_sector must not be empty" if not is_valid else ""
    return {"valid": is_valid, "description": desc}
