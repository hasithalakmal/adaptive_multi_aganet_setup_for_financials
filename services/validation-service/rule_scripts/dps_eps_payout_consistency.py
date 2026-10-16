def process(*args):
    try:
        dps, eps, payout = args
        if dps is None or eps is None or payout is None:
            return {"valid": False, "description": "Missing required fields"}
        if eps == 0:
            if dps == 0:
                valid = abs(payout) < 1e-9
                desc = "EPS=0, DPS=0; payout should be 0" if valid else "EPS=0, DPS=0; payout not 0"
            else:
                valid = False
                desc = "EPS=0 but DPS>0; payout undefined/infinite"
        else:
            expected = dps / eps
            tolerance = 0.01
            valid = abs(payout - expected) <= tolerance
            desc = f"Expected payout {expected:.4f}, got {payout}" if not valid else "Payout consistent with DPS/EPS"
        return {"valid": valid, "description": desc}
    except Exception as e:
        return {"valid": False, "description": str(e)}