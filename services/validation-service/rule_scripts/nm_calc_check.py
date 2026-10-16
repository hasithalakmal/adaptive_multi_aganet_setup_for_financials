def process(nm, netinc, rev):
    try:
        if rev is None or netinc is None:
            return {"valid": False, "description": "Missing netinc or rev"}
        if rev == 0:
            return {"valid": False, "description": "rev is zero"}
        expected = netinc / rev
        if nm is None:
            return {"valid": False, "description": "Missing nm"}
        if abs(nm - expected) <= 1e-4:
            return {"valid": True, "description": "nm matches netinc/rev"}
        else:
            return {"valid": False, "description": f"nm {nm} != netinc/rev {round(expected,6)}"}
    except Exception as e:
        return {"valid": False, "description": str(e)}