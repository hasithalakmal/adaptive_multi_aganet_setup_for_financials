def process(*args):
    try:
        interest, short, long = args[:3]
        total = (short or 0) + (long or 0)
        if total <= 0:
            return {"valid": False, "description": "Total debt must be positive"}
        rate = interest / total
        if rate < 0.15:
            return {"valid": True, "description": "Interest expense is within acceptable range"}
        return {"valid": False, "description": f"Interest expense ratio {rate:.2%} exceeds 15% threshold"}
    except Exception as e:
        return {"valid": False, "description": f"Error during validation: {e}"}