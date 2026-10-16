def process(total_non_current_liabilities,total_current_liabilities,total_liabilities):
    try:
        expected=float(total_non_current_liabilities)+float(total_current_liabilities)
        is_valid=abs(expected-total_liabilities)<1e-6
    except Exception:
        is_valid=False
    return {"valid":is_valid,"description":f"total_liabilities expected {expected} got {total_liabilities}"}