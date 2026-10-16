def process(grossprofit, operatingincome, netincome):
    try:
        gross = float(grossprofit)
        ops = float(operatingincome)
        net = float(netincome)
        valid = grossprofit is not None and operatingincome is not None and netincome is not None and gross >= ops >= net
    except Exception:
        valid = False
    desc = "Financial consistency check: Gross Profit >= Operating Income >= Net Income" if valid else "Violation: Gross Profit should be >= Operating Income >= Net Income"
    return {"valid": valid, "description": desc}
