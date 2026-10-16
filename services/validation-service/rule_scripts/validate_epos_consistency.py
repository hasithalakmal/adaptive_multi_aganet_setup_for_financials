import math
def process(profit_after_tax, headcount, basic_earnings_per_share):
    try:
        if headcount is None or headcount <= 0:
            return {"valid": False, "description": "Invalid or missing headcount"}
        implied_pat = basic_earnings_per_share * headcount
        if profit_after_tax == 0 and implied_pat != 0 or (profit_after_tax != 0 and implied_pat == 0):
            return {"valid": False, "description": "Zero mismatch between profit and implied profit"}
        if profit_after_tax == 0 or implied_pat == 0:
            return {"valid": True, "description": "Both implicitly zero"}
        ratio = min(abs(profit_after_tax), abs(implied_pat)) / max(abs(profit_after_tax), abs(implied_pat))
        valid = ratio > 0.8
        desc = f"EPS consistency ratio: {ratio:.2f}"
        return {"valid": valid, "description": desc}
    except Exception as e:
        return {"valid": False, "description": f"Error: {str(e)}"}