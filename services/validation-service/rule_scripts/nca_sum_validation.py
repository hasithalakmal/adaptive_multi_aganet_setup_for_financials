def process(*args):
    
    fa, ia, rua, ip, iaas, onca, total_nca = args
    try:
        sum_nca = sum([fa or 0, ia or 0, rua or 0, ip or 0, iaas or 0, onca or 0])
        valid = abs(sum_nca - total_nca) <= 0.01
        return {"valid": valid, "description": "Sum of non-current assets matches total" if valid else "Mismatch in non-current assets total"}
    except Exception as e:
        return {"valid": False, "description": str(e)}