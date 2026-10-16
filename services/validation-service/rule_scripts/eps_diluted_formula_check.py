import math

def process(net_income_m_usd, shares_diluted_m, eps_diluted):
    try:
        ni, sh, eps = float(net_income_m_usd), float(shares_diluted_m), float(eps_diluted)
        if sh <= 0:
            return {"valid": False, "description": "Diluted shares must be positive. Got: " + str(sh)}
        expected = ni / sh
        if not math.isfinite(expected) or not math.isfinite(eps):
            return {"valid": False, "description": "Non-finite values detected", }
        tol = abs(expected) * 0.05 + 0.005
        ok = abs(eps - expected) <= tol
        desc = "EPS matches formula (diff=%.6f, tol=%.6f)" % (abs(eps - expected), tol) if ok else "EPS mismatch: expected approx %.6f, got %.6f (diff=%.6f, tol=%.6f)" % (expected, eps, abs(eps - expected), tol)
        return {"valid": ok, "description": desc}
    except Exception as e:
        return {"valid": False, "description": "Error: " + str(e)}