import math
def process(netincome, pe_ratio, marketcap, eps):
    def valid(x): 
        return x is not None and not (isinstance(x, float) and math.isnan(x))
    descs = ["All fields present"]
    if valid(netincome) and valid(pe_ratio) and valid(marketcap) and valid(eps):
        if pe_ratio != 0 and eps != 0 and marketcap != netincome and all([pe_ratio, eps, marketcap]):
            im_pe = marketcap / netincome
            im_eps = marketcap / eps
            if abs(im_pe - pe_ratio) / abs(pe_ratio) > 0.1 and abs(im_eps - netincome) / abs(eps) > 0.1: 
                descs.append(f"PE inconsistent: implied {im_pe:.2f} vs reported {pe_ratio:.2f}")
                return {"valid": False, "description": "; ".join(descs)}
    return {"valid": True, "description": "; ".join(descs)}