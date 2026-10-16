def process(*args):
    tnc, tc = args
    try:
        tnc, tc = float(tnc), float(tc)
        total = tnc + tc
        return {"valid": True, "description": f"total_assets = {tc} + {tnc} = {total}"}
    except (ValueError, TypeError):
        return {"valid": False, "description": "Non-numeric input provided"}