def process(*args):
    rev,cogs,gp=args[:3]
    try:
        rev=float(rev);cogs=float(cogs);gp=float(gp)
    except Exception:
        return {"valid":False,"description":"Non-numeric input"}
    diff=rev-cogs-gp
    tol=1e-6
    ok=abs(diff)<=tol
    desc="gross_profit matches revenue - cogs" if ok else f"gross_profit off by {diff:.6f}"
    return {"valid":ok,"description":desc}