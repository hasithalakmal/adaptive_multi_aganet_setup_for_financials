def process(*args):
    receivables, inventory, current_assets = args
    valid = (receivables >= 0 and inventory >= 0 and current_assets >= 0 and (receivables + inventory) <= current_assets)
    if valid:
        return {"valid": True, "description": "Receivables and Inventory fit within Current Assets"}
    else:
        issues = []
        if receivables < 0: issues.append("negative receivables")
        if inventory < 0: issues.append("negative inventory")
        if current_assets < 0: issues.append("negative current assets")
        if receivables + inventory > current_assets: issues.append("receivables + inventory exceed current assets")
        return {"valid": False, "description": "; ".join(issues)}