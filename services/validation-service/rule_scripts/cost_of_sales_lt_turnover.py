def process(turnover, cost_of_sales):
    valid = cost_of_sales < turnover
    desc = f"cost_of_sales ({cost_of_sales}) is less than turnover ({turnover})" if valid else f"cost_of_sales ({cost_of_sales}) is not less than turnover ({turnover})", 
    return {'valid': valid, 'description': desc}