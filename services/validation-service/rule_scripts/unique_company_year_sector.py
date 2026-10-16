def process(company_name, sector, country, reporting_year):
    key = (str(company_name).strip().lower(),
           str(sector).strip().lower(),
           str(country).strip().lower(),
           int(reporting_year))
    return {"valid": True, "description": f"Unique combo: {key}"}