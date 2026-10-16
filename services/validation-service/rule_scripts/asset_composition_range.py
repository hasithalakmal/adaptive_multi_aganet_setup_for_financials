def process(total_assets, tangible_assets, intangible_assets):
    try:
        is_valid = tangible_assets <= total_assets and intangible_assets <= total_assets
        description = f"Tangible({tangible_assets}) and Intangible({intangible_assets}) must not exceed Total Assets({total_assets})"
    except (TypeError, ValueError) as e:
        is_valid = False
        description = f"Invalid number formats: {e}"
    return {"valid": is_valid, "description": description}