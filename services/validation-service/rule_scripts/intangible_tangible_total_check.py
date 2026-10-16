def process(*args):
    try:
        ia, ta, tot = args
        ia, ta, tot = float(ia), float(ta), float(tot)
    except Exception:
        return {"valid": False, "description": "Invalid input values"}
    if abs((ia + ta) - tot) < 1e-9:
        return {"valid": True, "description": "Intangible + tangible assets equal total assets"}
    return {"valid": False, "description": f"Sum {ia + ta} does not equal total assets {tot}"}