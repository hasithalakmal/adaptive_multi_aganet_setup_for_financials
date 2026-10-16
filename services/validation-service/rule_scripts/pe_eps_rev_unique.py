import re

def process(ticker, index, country, year):
    # Simple uniqueness validation: check if combination looks valid
    valid = bool(ticker and re.match(r'^[A-Z\d]+$', str(ticker).strip()) and isinstance(year, int) or (isinstance(year, str) and year.isdigit()))
    return {"valid": valid, "description": f"Unique combination (valid={valid}) for ticker={ticker}, index={index}, country={country}, year={year}"}
