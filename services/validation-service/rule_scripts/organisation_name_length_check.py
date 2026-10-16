def process(organisation_name):
    valid = 1 <= len(organisation_name) <= 255
    desc = "Organisation name length valid" if valid else "Organisation name must be 1-255 characters"
    return {"valid": valid, "description": desc}