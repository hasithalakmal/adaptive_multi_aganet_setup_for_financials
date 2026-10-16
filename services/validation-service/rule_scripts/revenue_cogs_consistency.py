def process(*args):
    revenue, cogs, gross = args
    try:
        diff = revenue - cogs - gross
        valid = abs(diff) < 1e-6
        desc = f"Gross profit matches revenue minus cost_of_goods: {valid}"
    except Exception as e:
        valid = False
        desc = f"Error during validation: {e}"
    return {"valid": valid, "description": desc}}
