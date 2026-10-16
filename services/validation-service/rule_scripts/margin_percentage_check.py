def process(*args):
    gp, sales, gm_pct, ni, nm_pct = args
    tol = 1e-4
    if sales == 0:
        return {"valid": False, "description": "sales zero"}
    gm_calc = gp / sales
    nm_calc = ni / sales
    ok = abs(gm_calc - gm_pct) <= tol and abs(nm_calc - nm_pct) <= tol
    if ok:
        return {"valid": True, "description": "both margins within tolerance"}
    msgs = []
    if abs(gm_calc - gm_pct) > tol:
        msgs.append("grossmarginpct mismatch")
    if abs(nm_calc - nm_pct) > tol:
        msgs.append("netmarginpct mismatch")
    return {"valid": False, "description": ", ".join(msgs)}