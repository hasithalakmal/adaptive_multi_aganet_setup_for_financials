def process(*args):
    import math
    
    def valid_num(val):
        return val is not None and val != '' and val not in [None,]
    
    try:
        ocf = float(args[0]) if valid_num(args[0]) else 0.0
        icf = float(args[1]) if valid_num(args[1]) else 0.0
        fcf = float(args[2]) if valid_num(args[2]) else 0.0
        
        total_cf = ocf + icf + fcf
        is_zero = abs(total_cf) < 1e-6
        
        if is_zero:
            return {"valid": False, "description": "Total cash flow is zero, which is unusual"}
        
        return {"valid": True, "description": "Total cash flow is non-zero"}
    
    except (ValueError, TypeError, IndexError):
        return {"valid": False, "description": "Invalid input data format"}