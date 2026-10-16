import pandas as pd
def process(*args):
    a, b, c, d = args
    total = None
    try:
        total = float(a) + float(b) + float(c)
    except:
        total = None
    if total is None or pd.isna(total):
        return {"valid": False, "description": "sum could not be computed"}
    ok = abs(total - float(d)) < 0.01
    return {"valid": bool(ok), "description": ("sum OP+INV+FIN = %s matches net change %s" % (total, float(d))) if ok else ("mismatch: got %.2f expected %.2f" % (total, float(d)))}