import math

def process(*args):
    try:
        pbt, tax, paf = float(args[0]), float(args[1]), float(args[2])
        diff = abs((pbt - tax) - paf)
        tol = max(0.01, 0.001 * max(abs(pbt), abs(tax), abs(paf)))
        valid = diff <= tol
        desc = 'profit_before_tax - tax_charge equals profit_after_tax' if valid else 'profit_before_tax - tax_charge does not equal profit_after_tax'
        return {"valid": valid, "description": desc}
    except (ValueError, TypeError, IndexError):
        return {"valid": False, "description": "Invalid input values"}

if __name__ == "__main__":
    import json, sys
    print(json.dumps(process(*map(eval, sys.argv[1:]))))