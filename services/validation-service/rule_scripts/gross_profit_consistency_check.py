def process(*args):
    try:
        turnover, cost_of_sales, gross_earnings = args
        expected = turnover - cost_of_sales
        if gross_earnings == expected:
            return {"valid": True, "description": "Gross earnings consistent with turnover and cost of sales."}
        return {"valid": False, "description": f"Gross earnings {gross_earnings} != turnover {turnover} - cost_of_sales {cost_of_sales} = {expected}."}
    except Exception as e:
        return {"valid": False, "description": f"Error during validation: {e}"}
