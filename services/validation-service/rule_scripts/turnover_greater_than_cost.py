def process(turnover, cost_of_sales):
    try:
        t, c = float(turnover), float(cost_of_sales)
        if t > c:
            return {"valid": True, "description": "Turnover is greater than cost of sales"}
        else:
            return {"valid": False, "description": "Turnover is not greater than cost of sales"}
    except (TypeError, ValueError):
        return {"valid": False, "description": "Invalid input values"}