def process(shares_basic_m, shares_diluted_m):
 null_check = (shares_basic_m is None) or (shares_diluted_m is None)
 if null_check:
  return {"valid": False, "description": "Both inputs must be provided"}
 valid = shares_diluted_m >= shares_basic_m
 desc = "Diluted shares >= Basic shares" if valid else "Diluted shares < Basic shares"
 return {"valid": valid, "description": desc}