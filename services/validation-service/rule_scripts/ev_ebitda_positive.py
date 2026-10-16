import pandas as pd

def process(ev_ebitda):
    def is_valid(val):
        if pd.isna(val):
            return False
        if not isinstance(val, (int, float)):
            try:
                val = float(val)
            except (ValueError, TypeError):
                return False
        return val > 0

    valid = is_valid(ev_ebitda)
    return {"valid": valid, "description": f"EV/EBITDA is {'positive' if valid else 'not positive or invalid'}"}