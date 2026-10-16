def process(*args):
    stb, trade_pay, other = args[0], args[1], args[2]
    total = args[3]
    calculated = stb + trade_pay + other
    valid = abs(calculated - total) < 0.01
    return {"valid": valid, "description": f"Calculated sum {calculated} vs reported {total}"}