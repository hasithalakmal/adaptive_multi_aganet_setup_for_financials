def process(grossmarginpct, grossprofit, sales, netmarginpct, netincome):
    def check_margin(actual, expected):
        return abs(actual - expected) <= 0.1
    
    try:
        expected_gm = (grossprofit / sales) * 100 if sales != 0 else 0
        expected_nm = (netincome / sales) * 100 if sales != 0 else 0
        
        gm_valid = check_margin(grossmarginpct, expected_gm)
        nm_valid = check_margin(netmarginpct, expected_nm)
        
        valid = gm_valid and nm_valid
        
        if valid:
            desc = "Margin calculations are consistent."
        else:
            if not gm_valid and not nm_valid:
                desc = "Both gross and net margin percentages are inconsistent."
            elif not gm_valid:
                desc = "Gross margin percentage is inconsistent with gross profit/sales."
            else:
                desc = "Net margin percentage is inconsistent with net income/sales."
        
        return {"valid": valid, "description": desc}
    except (TypeError, ZeroDivisionError):
        return {"valid": False, "description": "Invalid input values for margin calculation."}