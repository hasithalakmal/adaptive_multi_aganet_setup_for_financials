def process(*args):
    mc, ta = args[:2]
    try:
        mc_f, ta_f = float(mc), float(ta)
        valid = not (ta_f>0 and mc_f>10*ta_f)
    except Exception:
        valid = False
    desc = "market_cap_b_usd is within a realistic range relative to total_assets_m_usd" if valid else "market_cap_b_usd exceeds 10× total_assets_m_usd or invalid inputs"
    return {"valid": valid, "description": desc}
