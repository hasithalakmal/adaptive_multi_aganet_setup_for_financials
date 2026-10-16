import re

def process(sales, grossprofit, operatingincome, netincome, grossmarginpct, netmarginpct):
    if not sales:
        return {"valid": False, "description": "Sales is zero or not provided"}
    
    gross_margin_calculated = (grossprofit / sales) * 100 if sales else 0
    net_margin_calculated = (netincome / sales) * 100 if sales else 0
    
    gross_margin_valid = abs(gross_margin_calculated - grossmarginpct) < 0.5
    net_margin_valid = abs(net_margin_calculated - netmarginpct) < 0.5
    
    validation_passed = gross_margin_valid and net_margin_valid
    description = "Margins validated successfully" if validation_passed else "Margin mismatches detected"
    
    return {"valid": validation_passed, "description": description}