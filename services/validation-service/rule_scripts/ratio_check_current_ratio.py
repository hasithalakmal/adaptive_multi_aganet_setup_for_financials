def process(*args):
    try:
        assets, liabilities = args[:2]
        if liabilities == 0:
            return {"valid": False, "description": "Liabilities cannot be zero"}
        ratio = assets / liabilities
        if 0.5 <= ratio <= 5:
            return {"valid": True, "description": f"Current ratio {ratio:.2f} within bounds"}
        else:
            return {"valid": False, "description": f"Current ratio {ratio:.2f} out of bounds (0.5-5)"}
    except Exception as e:
        return {"valid": False, "description": f"Error: {e}"}
