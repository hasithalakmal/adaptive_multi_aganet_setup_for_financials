import re
def process(*args):
    try:
        cash, rec, inv, ca = [float(x) for x in args]
    except (ValueError, TypeError):
        return {"valid": False, "description": "Invalid input types"}
    rec_sum = cash + rec + inv
    valid = ca >= rec_sum - 1e-6
    desc = f"Current assets ${ca:,.2f}M >= sum of cash ${cash:,.2f}M + receivables ${rec:,.2f}M + inventory ${inv:,.2f}M"
    return {"valid": valid, "description": desc}