import re
def process(fiscal_year_end):
    try:
        if not fiscal_year_end:
            return {"valid": False, "description": "fiscal_year_end is empty"}
        s = str(fiscal_year_end).strip()
        if re.match(r'^\d{4}(-\d{2})?(-\d{2})?$', s):
            year = int(s[:4])
            if 1990 <= year <= 2050:
                return {"valid": True, "description": f"Valid fiscal year end: {s}"}
            else:
                return {"valid": False, "description": f"Year {year} out of range 1990-2050"}
        else:
            return {"valid": False, "description": "Invalid format for fiscal_year_end"}
    except Exception as e:
        return {"valid": False, "description": f"Error: {str(e)}"}