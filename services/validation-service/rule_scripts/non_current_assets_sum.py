def process(*args):
    try:
		    vals = args[:6]
		    total = args[6]
		    # Handle None as 0
		    summable = [v if v is not None else 0 for v in vals]
		    computed = sum(summable)
		    is_valid = (total == computed)
		    description = "Valid: total_non_current_assets equals the sum of components" if is_valid else "Invalid: total_non_current_assets does not equal the sum of components"
		    return {"valid": is_valid, "description": description}
		except IndexError:
		    return {"valid": False, "description": "Missing required arguments"}
		except Exception as e:
		    return {"valid": False, "description": f"Error: {str(e)}"}