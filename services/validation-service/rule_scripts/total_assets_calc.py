import math

def process(*args):
    a, b, c = args[0], args[1], args[2]
    if None in (a, b, c):
        return {"valid": True, "description": "Missing values, skipping validation"}
    if not all(isinstance(x, (int, float)) for x in (a, b, c)):
        return {"valid": False, "description": "Asset values must be numeric"}
    expected = a + b
    diff = math.fabs(expected - c)
    tolerance = max(abs(a), abs(b), abs(c)) * 1e-6 + 0.01
    if diff <= tolerance:
        return {"valid": True, "description": f"Total assets ({c}) matches sum of non-current ({a}) and current assets ({b})"}
    return {"valid": False, "description": f"Sum of non-current assets ({a}) and current assets ({b}) is {expected}, but total assets reported as {c}"}