def process(*args):
    try:
        receivables, current_assets = args
        valid = float(receivables) <= float(current_assets)
        desc = "Receivables within current assets" if valid else "Receivables exceed current assets"
    except Exception as e:
        valid = False
        desc = f"Invalid input: {e}"
    return {"valid": valid, "description": desc}