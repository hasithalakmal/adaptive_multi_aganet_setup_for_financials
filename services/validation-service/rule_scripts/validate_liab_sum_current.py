def process(*args):
    stb, tp, ocl, tcl = args[:4]
    try:
        total = float(stb) + float(tp) + float(ocl)
        tcl_float = float(tcl)
        valid = abs(total - tcl_float) < 0.01
        return {"valid": valid, "description": f"Sum of liabilities is {total}; reported is {tcl_float}", }
    except (ValueError, TypeError):
        return {"valid": False, "description": "Error in converting values to float"}