def process(*args):
    total, intangible, tangible, current = map(float, args)
    ok = abs(total - (intangible + tangible + current)) < 1e-6
    return {"valid": ok, "description": "Sum matches" if ok else "Mismatch"}
