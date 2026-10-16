def process(pe, ev_ebitda, netinc, ebitda):
    try:
        pe_f, ev_f = float(pe), float(ev_ebitda)
        ni_f, eb_f = float(netinc), float(ebitda)
        valid = pe_f > 0 and ev_f > 0 and ni_f > 0 and eb_f > 0
        valid &= pe_f < 500 and ev_f < 100
        return {"valid": valid, "description": "All valuations positive within range" if valid else "Invalid: valuations negative, zero, or out of range"}
    except (ValueError, TypeError):
        return {"valid": False, "description": "Non-numeric input detected"}