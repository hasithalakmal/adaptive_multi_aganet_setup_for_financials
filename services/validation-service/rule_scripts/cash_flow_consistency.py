import math

def process(*args):
    net, op, inv, fin = args
    if any(not isinstance(x, (int, float)) or (isinstance(x, float) and math.isnan(x)) for x in [net, op, inv, fin]):
        return {"valid": False, "description": "Invalid input types"}
    total = op + inv + fin
    if abs(net - total) < 1e-6:
        return {"valid": True, "description": "Consistent"}
    return {"valid": False, "description": f"Mismatch: net_change_in_cash={net} != sum({op},{inv},{fin})={total}"}