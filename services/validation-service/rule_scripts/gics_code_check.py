import re

def process(*args):
    gics_sector,gics_sub_industry=args
    def ok(val,pat):
        return isinstance(val,str) and re.fullmatch(pat,val)
    valid=ok(gics_sector,r"\d{2}") and ok(gics_sub_industry,r"\d{4}")
    return {"valid":valid,"description":"" if valid else "Invalid GICS codes"}
