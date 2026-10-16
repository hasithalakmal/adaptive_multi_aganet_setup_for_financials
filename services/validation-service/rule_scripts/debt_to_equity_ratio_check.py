def process(*args):
    try:
        short, long, equity = args
        short = float(short)
        long = float(long)
        equity = float(equity)
        if equity <= 0:
            return {"valid": False, "description": "Equity must be positive"}
        ratio = (short + long) / equity
        if 0 <= ratio <= 10:
            return {"valid": True, "description": f"Ratio {ratio:.2f} within acceptable range"}
        else:
            return {"valid": False, "description": f"Ratio {ratio:.2f} out of range"}
    except Exception as e:
        return {"valid": False, "description": f"Invalid input: {e}"}