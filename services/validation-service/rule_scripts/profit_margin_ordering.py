def process(*args):
    gm, om, nm = (args + [0]*3)[:3]
    valid = float(gm) >= float(om) >= float(nm)
    desc = ("Gross Margin (%s) >= Operating Margin (%s) >= Net Margin (%s)" %
            (gm, om, nm)) if valid else (
            "Error: GM (%s) < OM (%s) < NM (%s) violates hierarchy" % (gm, om, nm))
    return {"valid": valid, "description": desc}