import math
def process(*args):
    try:
        total_assets, tangible_assets, intangible_assets = args
        vals = [total_assets, tangible_assets, intangible_assets]
        if any(v is None or (isinstance(v, float) and math.isnan(v)) for v in vals):
            return {"valid": False, "description": "Null or NaN values present"}
        if not all(isinstance(v, (int, float)) for v in vals):
            return {"valid": False, "description": "Non-numeric values present"}
        if total_assets < tangible_assets + intangible_assets:
            return {"valid": False, "description": "Total assets less than tangible plus intangible assets"}
        return {"valid": True, "description": "Asset composition is valid"}
    except Exception:
        return {"valid": False, "description": "Error during validation"}