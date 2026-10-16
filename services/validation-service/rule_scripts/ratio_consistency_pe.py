import re

def process(marketcap, netincome, pe_ratio):
    try:
        mc = float(marketcap)
        ni = float(netincome)
        pe = float(pe_ratio)
        if ni <= 0:
            return {"valid": True, "description": "Non-positive Net Income; PE validation skipped"}
        expected = mc / ni
        valid = abs(pe - expected) <= max(0.05 * abs(expected), 0.5)
        desc = f"PE={pe:.2f} vs expected {expected:.2f} (marketcap/netincome)"
        return {"valid": valid, "description": desc}
    except (ValueError, TypeError, ZeroDivisionError):
        return {"valid": False, "description": "Invalid input values"}