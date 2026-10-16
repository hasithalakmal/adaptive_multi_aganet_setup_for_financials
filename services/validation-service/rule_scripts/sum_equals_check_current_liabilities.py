def process(*args):
    if len(args) != 4:
        return {"valid": False, "description": "Expected 4 arguments: short_term_borrowings, trade_payables, other_current_liabilities, total_current_liabilities"}
    try:
        short, trade, other, total = args
        short = float(short)
        trade = float(trade)
        other = float(other)
        total = float(total)
    except Exception:
        return {"valid": False, "description": "All inputs must be numeric"}
    calc = short + trade + other
    if abs(calc - total) < 1e-6:
        return {"valid": True, "description": "Total current liabilities matches sum of components"}
    else:
        return {"valid": False, "description": f"Mismatch: sum={calc}, total={total}"}