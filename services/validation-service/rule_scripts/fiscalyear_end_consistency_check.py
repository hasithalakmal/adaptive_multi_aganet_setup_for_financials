def process(*args):
    try:
        fy_end, rpt_year = args[:2]
        # Extract year from fiscalyearend (accept YYYY or YYYY-MM-DD or similar)
        if isinstance(fy_end, (int, float)):
            fy_year = int(fy_end)
        else:
            fy_str = str(fy_end).strip()
            fy_year = int(fy_str[-4:]) if fy_str[-4:].isdigit() else None
        rpt_year = int(rpt_year)
        valid = fy_year == rpt_year
        desc = "Fiscal year end matches report year" if valid else f"Fiscal year end year ({fy_year}) does not match report year ({rpt_year})"
    except Exception as e:
        valid = False
        desc = f"Error during validation: {e}"
    return {"valid": valid, "description": desc}
