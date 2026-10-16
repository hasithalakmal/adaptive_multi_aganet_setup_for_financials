import json
def process(*args):
    try:
        ca, cash, rec, inv = args
        if any(v is None for v in [ca, cash, rec, inv]): return {"valid": False, "description": "Missing values"}
        total = cash + rec + inv
        if abs(total - ca) < 1e-6: return {"valid": True, "description": "Exact match"}
        ratio = total / ca
        if 0 < ratio < 1.01 and abs(1 - ratio) < 0.05: return {"valid": True, "description": "Within 5% tolerance"}
        return {"valid": False, "description": f"Mismatch: CA={ca}, Sum={total}, Ratio={ratio:.4f}"}
    except Exception:
        return {"valid": False, "description": "Invalid types"}
