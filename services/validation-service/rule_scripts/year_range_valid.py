import pandas as pd

def process(*args):
    reporting_year=args[0]
    try:
        year=int(reporting_year)
    except Exception:
        return {"valid":False,"description":"not an integer"}
    if 1990<=year<=2026:
        return {"valid":True,"description":"valid"}
    return {"valid":False,"description":"out of range"}
