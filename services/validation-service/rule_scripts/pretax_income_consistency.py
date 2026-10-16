def process(*args):
    op_inc = args[0]
    int_exp = args[1]
    pretax_inc = args[2]
    
    try:
        expected = float(op_inc) - float(int_exp)
        actual = float(pretax_inc)
    except (ValueError, TypeError):
        return {"valid": False, "description": "Non-numeric input values"}
    
    # Use a tolerance for floating point comparison
    is_valid = abs(expected - actual) < 1e-6
    
    return {"valid": is_valid, "description": "Pretax income consistency check"}