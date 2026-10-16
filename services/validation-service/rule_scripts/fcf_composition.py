import re

def process(fcf_m_usd, operating_cf_m_usd):
    try:
        fcf = float(fcf_m_usd)
        op_cf = float(operating_cf_m_usd)
    except (TypeError, ValueError):
        return {"valid": False, "description": "Invalid input: non-numeric values"}
    
    is_valid = fcf <= op_cf
    desc = f"FCF {fcf} <= Operating CF {op_cf}"
    
    return {"valid": is_valid, "description": desc}