import re

def process(industry_classification):
    valid = False
    if isinstance(industry_classification, str) and industry_classification.strip():
        tokens = [t.strip() for t in industry_classification.split('|') if t.strip()]
        if tokens and all(len(t) >= 1 for t in tokens):
            valid = True
    return {
        "valid": valid,
        "description": "Industry classification is non-empty and contains at least one sector token." if valid else "Industry classification is empty or invalid."
    }