def process(grossprofit, sales, grossmarginpct):
    try:
        if sales == 0:
            valid = grossmarginpct == 0
            desc = "Sales zero, margin must be zero"
        else:
            expected = (grossprofit / sales) * 100
            valid = abs(expected - grossmarginpct) <= 1e-6
            desc = "Matches" if valid else f"Expected {expected:.2f}"
        return {"valid": valid, "description": desc}
    except Exception as e:
        return {"valid": False, "description": str(e)}