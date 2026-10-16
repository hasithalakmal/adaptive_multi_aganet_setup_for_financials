def process(rev, eps):
    try:
        if eps == 0:
            return {"valid": False, "description": "EPS is zero; division not possible"}
        pe = rev / eps
        return {"valid": True, "description": f"Computed PE={pe:.6f} from rev and eps"}
    except Exception as e:
        return {"valid": False, "description": str(e)}