def process(pbit, fc, pbt):
    if not all(isinstance(x, (int, float)) for x in [pbit, fc, pbt]):
        return {"valid": False, "description": "Inputs must be numeric"}
    if abs(pbit - fc - pbt) > 0.01:
        return {"valid": False, "description": "PBT should equal PBIT - FC"}
    return {"valid": True, "description": "Reconciliation correct"}