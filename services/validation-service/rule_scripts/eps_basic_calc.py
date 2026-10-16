import re
import math
def process(net_income_m_usd, shares_basic_m, eps_basic):
    ni = str(net_income_m_usd).strip().replace(',', '')
    sh = str(shares_basic_m).strip().replace(',', '')
    ep = str(eps_basic).strip().replace(',', '')
    try:
        ni_f = float(ni); sh_f = float(sh); ep_f = float(ep)
    except:
        return {"valid": False, "description": "Non-numeric values"}
    if math.isnan(ni_f) or math.isnan(sh_f) or math.isnan(ep_f):
        return {"valid": False, "description": "NaN values"}
    if sh_f == 0:
        return {"valid": False, "description": "Zero shares"}
    if abs(ep_f - (ni_f / sh_f)) < 0.01:
        return {"valid": True, "description": "EPS matches calculated value"}
    else:
        return {"valid": False, "description": "Mismatch in EPS calculation"}