def process(*args):
    ni, sb, eb, sd, ed = args
    exp_b = ni / sb if sb else None
    exp_d = ni / sd if sd else None
    eb_ok = bool(eb) and abs(eb - exp_b) <= 0.01
    ed_ok = bool(ed) and abs(ed - exp_d) <= 0.01
    return {"valid": eb_ok and ed_ok, "description": f"Basic matches: {eb_ok}, Diluted matches: {ed_ok}"}