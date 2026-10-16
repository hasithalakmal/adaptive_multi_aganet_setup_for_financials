def process(sales, grossprofit, operatingincome):
    valid = True
    parts = []
    if sales is not None and grossprofit is not None:
        if sales < grossprofit:
            valid = False
            parts.append("Sales < Gross Profit")
    if grossprofit is not None and operatingincome is not None:
        if grossprofit < operatingincome:
            valid = False
            parts.append("Gross Profit < Operating Income")
    desc = valid and "OK" or "; ".join(parts)
    return {"valid": valid, "description": desc}