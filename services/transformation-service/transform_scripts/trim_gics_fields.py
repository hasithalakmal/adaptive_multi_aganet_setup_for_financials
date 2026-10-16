def process(*args):
    gics_sector, gics_sub_industry = args
    return {"outputs": {"gics_sector": gics_sector.strip(), "gics_sub_industry": gics_sub_industry.strip()}}