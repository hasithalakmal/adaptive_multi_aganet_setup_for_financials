import pandas as pd

def process(*args):
    sga = args[0]
    if isinstance(sga, (int, float, np.number)) and not pd.isna(sga) and sga >= 0:
        return {"valid": True, "description": "SGA is non-negative"}
    elif sga is None or (isinstance(sga, float) and pd.isna(sga)):
        return {"valid": False, "description": "SGA is null/NaN"}
    else:
        return {"valid": False, "description": "SGA is negative or invalid type"}