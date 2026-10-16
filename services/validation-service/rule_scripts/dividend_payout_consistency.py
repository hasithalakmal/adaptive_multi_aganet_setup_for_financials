def process(eps, dps, payout):
    if any(v is None or v == 0 for v in [eps, dps, payout]):
        return {"valid": True, "description": "Input fields are zero or None, skipping validation."}
    computed_payout = dps / eps
    tolerance = 0.01
    valid = abs(computed_payout - payout) <= tolerance
    return {"valid": valid, "description": f"Computed payout {computed_payout:.4f} matches reported payout {payout} within tolerance {tolerance}." if valid else f"Mismatch: computed payout {computed_payout:.4f} vs reported {payout}."}
