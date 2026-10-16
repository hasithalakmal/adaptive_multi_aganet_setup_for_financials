def process(*args):
    sector, sub = args
    # tiny sample of GICS taxonomy for validation
    sectors = {"Energy","Materials","Industrials","Consumer Discretionary","Consumer Staples","Health Care","Financials","Information Technology","Communication Services","Utilities","Real Estate"}
    sub_map = {
        "Energy": {"Oil & Gas Exploration & Production","Oil & Gas Refining & Marketing"},
        "Health Care": {"Pharmaceuticals","Health Care Equipment"},
        "Information Technology": {"Software","Technology Hardware"},
    }
    valid = sector in sectors and (sector not in sub_map or sub in sub_map[sector])
    desc = "Valid GICS pair" if valid else f"Invalid GICS: sector={sector!r}, sub_industry={sub!r}"
    return {"valid": valid, "description": desc}
