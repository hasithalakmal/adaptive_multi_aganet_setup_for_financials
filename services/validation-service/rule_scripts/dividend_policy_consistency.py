import math

def process(dps, payout, eps):
    try:
        dps, payout, eps = float(dps), float(payout), float(eps)
        if math.isnan(dps) or math.isnan(payout) or math.isnan(eps):
            return {"valid": False, "description": "Inputs contain NaN values."}
        if eps <= 0:
            return {"valid": False, "description": "EPS must be positive for this consistency check."}
        condition_holds = True
        reason = ""
        if payout == 0:
            if dps != 0:
                condition_holds = False
                reason = f"Payout ratio is 0 but DPS is {dps}. Expected DPS to be 0."
        elif payout > 0:
            if not (dps > 0):
                condition_holds = False
                reason = f"Payout ratio is {payout} (>0) but DPS is {dps}. Expected DPS to be >0."
        else:
            return {"valid": False, "description": f"Payout ratio is {payout}. Expected non-negative value."}
        description = reason if not condition_holds else f"Consistent: payout={payout}, dps={dps}, eps={eps}."
        return {"valid": condition_holds, "description": description}
    except Exception as e:
        return {"valid": False, "description": f"Error during validation: {str(e)}"}