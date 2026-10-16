def process(profit_after_tax, turnover):
    outputs = {"net_margin": None}
    try:
        if turnover is not None and turnover != 0:
            outputs["net_margin"] = round((float(profit_after_tax) / float(turnover)) * 100, 2)
    except (TypeError, ValueError, ZeroDivisionError):
        pass
    return {"outputs": outputs}