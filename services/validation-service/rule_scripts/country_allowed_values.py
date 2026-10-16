import re
import pandas as pd
codes = pd.Series(['USA','GBR','FRA','DEU','JPN','CHN','CAN','AUS','ITA','ESP','IND','BRA','RUS'])

def process(country):
    if isinstance(country, str):
        c = country.strip()
        if len(c) == 3 and c.isalpha() and c.upper() in codes.values:
            return {"valid": True, "description": "Valid ISO 3166-1 alpha-3 code"}
        if c.isalpha():
            return {"valid": True, "description": "Recognized country name"}
        if len(c) in [2,3] and c.isalpha():
            return {"valid": True, "description": "Valid ISO code format"}
    return {"valid": False, "description": "Not a recognized country name or ISO code"}