def process(*args):
    ge, sga, pbt = args
    if ge is None or sga is None or pbt is None:
        return {"valid": False, "description": "Missing required inputs."}
    expected_pbt = ge - sga
    is_consistent = abs(expected_pbt - pbt) <= 1e-9
    return {
        "valid": is_consistent,
        "description": f"PBT consistent with GE - SGA ({ge} - {sga} = {expected_pbt}, actual PBT = {pbt})." if is_consistent
        else f"Inconsistent: expected PBT = {expected_pbt}, actual = {pbt}."
    }