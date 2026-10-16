def process(*args):
    sector, sub = args[:2]
    # simple heuristic: sub‑industry should start with sector code prefix (first 2 chars)
    # allow a small set of known sector prefixes
    valid_prefixes={'10':'Energy','15':'Materials','20':'Industrials','25':'Consumer Discretionary','30':'Consumer Staples','35':'Health Care','40':'Financials','45':'Information Technology','50':'Communication Services','55':'Utilities','60':'Real Estate','65':'Energy'}
    prefix=str(sector)[:2]
    if prefix in valid_prefixes and isinstance(sub,str) and sub.lower().startswith(prefix):
        return {"valid":True,"description":"Sub‑industry matches sector prefix."}
    return {"valid":False,"description":"Sub‑industry does not correspond to sector."}