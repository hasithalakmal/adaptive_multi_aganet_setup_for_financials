def process(*args):
    if len(args)!=3:
        return {"valid":False,"description":"expected 3 inputs"}
    rev,cog,gp=args
    try:
        rev=float(rev); cog=float(cog); gp=float(gp)
    except Exception:
        return {"valid":False,"description":"non‑numeric input"}
    expected=rev-cog
    tol=abs(expected)*1e-3+1e-6
    valid=abs(gp-expected)<=tol
    desc="ok" if valid else f"gross profit {gp} != revenue {rev} - COG {cog} (expected {expected:.3f})"
    return {"valid":valid,"description":desc}
