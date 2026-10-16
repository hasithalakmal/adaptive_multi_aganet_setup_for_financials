def process(*args):
    inventory = args[0]
    if inventory is None:
        return {"valid": False, "description": "Inventory value is null."}
    try:
        inventory = float(inventory)
    except (ValueError, TypeError):
        return {"valid": False, "description": "Inventory value is not numeric."}
    if inventory < 0:
        return {"valid": False, "description": "Inventory is negative."}
    return {"valid": True, "description": "Inventory is valid (non-negative)."}