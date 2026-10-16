def process(*args):
    try:
        pe, eps, marketcap = args
        if any(v is None for v in (pe, eps, marketcap)):
            return {"valid": False, "description": "Missing input values"}
        # basic type conversion
        pe = float(pe)
        eps = float(eps)
        marketcap = float(marketcap)
        estimated = pe * eps
        # allow 10% relative error
        if marketcap == 0:
            valid = estimated == 0
        else:
            rel_err = abs(estimated - marketcap) / marketcap
            valid = rel_err <= 0.1
        desc = "OK" if valid else f"Estimated market cap {estimated:.2f} differs from actual {marketcap:.2f} by >10%"
        return {"valid": valid, "description": desc}
    except Exception as e:
        return {"valid": False, "description": f"Error: {e}"}
