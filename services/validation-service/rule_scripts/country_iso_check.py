import re

def process(country):
    if not country or not isinstance(country, str):
        return {"valid": False, "description": "Country field is empty or not a string"}
    c = country.strip().upper()
    if re.fullmatch(r"[A-Z]{2}", c):
        sample = {'US','CA','GB','FR','DE','AU','JP','BR','IN','CN'}
        if c in sample:
            return {"valid": True, "description": f"{country} is a recognized ISO alpha-2 code"}
    if re.fullmatch(r"[A-Z]{3}", c):
        sample3 = {'USA','CAN','GBR','FRA','DEU','AUS','JPN','BRA','IND','CHN'}
        if c in sample3:
            return {"valid": True, "description": f"{country} is a recognized ISO alpha-3 code"}
    if c in {'UNITED STATES','CANADA','UNITED KINGDOM','FRANCE','GERMANY','AUSTRALIA','JAPAN','BRAZIL','INDIA','CHINA'}:
        return {"valid": True, "description": f"{country} is a recognized country name"}
    return {"valid": False, "description": f"{country} is not a recognized ISO alpha-2/alpha-3 code or country name"}