def process(fiscal_year_end):
    import datetime
    import re
    if not isinstance(fiscal_year_end, str):
        return {"valid": False, "description": "fiscal_year_end must be a string"}
    # Strip and try common formats
    s = fiscal_year_end.strip()
    # If numeric, treat as year
    if re.fullmatch(r"\d{4}", s):
        year = int(s)
        now = datetime.date.today().year
        if year < 1900:
            return {"valid": False, "description": "Year must be at least 1900"}
        if year > now + 1:
            return {"valid": False, "description": "Year must not be in the future"}
        return {"valid": True, "description": "Valid fiscal year"}
    return {"valid": False, "description": "fiscal_year_end must be a 4-digit year"}