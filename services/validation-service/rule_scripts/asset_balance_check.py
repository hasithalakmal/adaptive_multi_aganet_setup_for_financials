def process(*args):
    try:
        total_assets, current_assets = float(args[0]), float(args[1])
        valid = total_assets >= current_assets
        return {"valid": valid, "description": f"Total Assets ({total_assets:.2f}) {'>=' if valid else '<'} Current Assets ({current_assets:.2f})"}
    except (ValueError, TypeError, IndexError) as e:
        return {"valid": False, "description": f"Invalid input: {str(e).strip()}"}