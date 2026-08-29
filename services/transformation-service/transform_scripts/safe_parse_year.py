import re

def process(*args):
    date_or_year = args[0]
    if date_or_year is None or str(date_or_year).strip() in ("", "nan", "NaN", "null", "Null", "NULL", "None"):
        return {"outputs": {"fiscal_year": None}}

    raw = str(date_or_year).strip()

    # Try direct 4-digit year first (e.g. "2020")
    if re.fullmatch(r"\d{4}", raw):
        return {"outputs": {"fiscal_year": int(raw)}}

    # Search for a 4-digit year anywhere in the string (e.g. "2020-12-31", "31/12/2020", "FY2020")
    # Use word-boundary-like pattern that also matches after alpha chars (e.g. "FY2021")
    match = re.search(r"(?<!\d)(19\d{2}|20\d{2})(?!\d)", raw)
    if match:
        return {"outputs": {"fiscal_year": int(match.group(1))}}

    # Fallback: try parsing as float then int
    try:
        return {"outputs": {"fiscal_year": int(float(raw))}}
    except (ValueError, TypeError):
        pass

    return {"outputs": {"fiscal_year": None}}
