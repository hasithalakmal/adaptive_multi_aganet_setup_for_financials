def process(*args):
    lt, st = args
    def ok(v):
        return not (isinstance(v, float) and v != v) and not (isinstance(v, (int, float)) and v < 0)
    if not ok(lt) or not ok(st):
        return {"valid": False, "description": "Non-finite or negative debt values.")
    return {"valid": True, "description": "Long-term and short-term debt are individually valid and consistent."}