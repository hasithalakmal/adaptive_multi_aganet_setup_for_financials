def process(*args):
    t_nc, t_c, t = args[:3]
    valid = all(isinstance(x, (int, float)) for x in (t_nc, t_c, t)) and t_nc <= t and t_c <= t
    desc = "Non-current total <= total and Current total <= total."
    return {"valid": valid, "description": desc}