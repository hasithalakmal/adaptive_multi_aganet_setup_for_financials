def process(current_assets, inventory, receivables):
    if current_assets < 0:
        description = "Invalid: Current assets are negative: {}".format(current_assets)
        return {"valid": False, "description": description}
    if (inventory or 0) + (receivables or 0) > current_assets * 1.1:
        description = "Invalid: Inventory ({}) + Receivables ({}) exceed Current Assets ({}) by more than 10% tolerance".format(
            inventory, receivables, current_assets)
        return {"valid": False, "description": description}
    if inventory and inventory > current_assets:
        description = "Warning: Inventory ({}) exceeds Current Assets ({}), review data or note other current asset categories".format(inventory, current_assets)
        return {"valid": True, "description": description}
    if receivables and receivables > current_assets:
        description = "Warning: Receivables ({}) exceeds Current Assets ({}), review data or note other current asset categories".format(receivables, current_assets)
        return {"valid": True, "description": description}
    description = "Valid: Inventory and Receivables are within Current Assets bounds"
    return {"valid": True, "description": description}