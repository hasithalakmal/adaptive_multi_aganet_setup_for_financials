import math

def process(marketcap, pb_ratio):
    valid = True
    msg = "Check passed"
    
    if pb_ratio is None or not isinstance(pb_ratio, (int, float)):
        valid = False
        msg = "pb_ratio must be a number"
    elif math.isnan(pb_ratio) or math.isinf(pb_ratio):
        valid = False
        msg = "pb_ratio must be finite"
    elif pb_ratio <= 0:
        # Negative or zero is invalid if marketcap is positive
        if marketcap is not None and isinstance(marketcap, (int, float)) and marketcap > 0:
            valid = False
            msg = "pb_ratio should be positive if marketcap is positive"
    
    return {"valid": valid, "description": msg}