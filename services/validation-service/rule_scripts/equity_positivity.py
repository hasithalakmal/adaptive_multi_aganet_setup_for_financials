def process(*args):
    total_equity = args[0] if args else 0
    is_valid = total_equity >= 0
    description = (
        f"Total equity is {'valid (non-negative)' if is_valid else 'negative, which is invalid (liabilities exceed assets)'}"
    )
    return {"valid": is_valid, "description": description}