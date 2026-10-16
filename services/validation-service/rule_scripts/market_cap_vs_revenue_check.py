def process(*args):
    try:
        market_cap, revenue = args
        if revenue == 0:
            return {"valid": False, "description": "Revenue cannot be zero"}
        ratio = market_cap / revenue
        valid = 0.1 <= ratio <= 100
        desc = f"Ratio {ratio:.2f} {'within' if valid else 'outside'} realistic range"
        return {"valid": valid, "description": desc}
    except Exception as e:
        return {"valid": False, "description": str(e)}