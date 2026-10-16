import math

def process(netincome, sales):
    if netincome is None or sales is None:
        return {"valid": False, "description": "Missing values"}
    if not isinstance(netincome, (int, float)) or not isinstance(sales, (int, float)):
        return {"valid": False, "description": "Invalid types"}
    if math.isnan(netincome) or math.isnan(sales):
        return {"valid": False, "description": "NaN values"}
    
    # Handle negative sales (rare but allowed)
    # If sales <= 0, we cannot strictly bound netincome < sales in the conventional sense for validation
    # usually implies sales > 0. If sales < 0, netincome SHOULD be < sales? 
    # Business logic: If sales are negative (refunds?), net income > sales is likely weird, but 
    # the rule says "typically netincome < sales".
    # Let's interpret: if sales > 0, netincome must be < sales.
    # If sales < 0, let's allow it or simply check if netincome is significantly larger? 
    # Standard check: if netincome >= sales and sales > 0: invalid.
    
    if sales > 0:
        if netincome >= sales:
            return {"valid": False, "description": "Net income exceeds sales"}
    else:
        # If sales <= 0, it's an edge case. Usually valid if data is clean.
        pass

    return {"valid": True, "description": "Valid"}
