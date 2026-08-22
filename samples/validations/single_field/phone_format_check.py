"""
SINGLE_FIELD validation — phone_format_check
Accepts international and local phone numbers.
Allows digits, spaces, dashes, dots, parentheses, and a leading '+'.

Input param (index 0):  text_value (TEXT)

Returns: { "valid": bool, "description": str }
"""
import re


def process(*args):
    value = args[0]
    if value is None or str(value).strip() == "":
        return {"valid": False, "description": "Phone number is empty."}
    cleaned = str(value).strip()
    pattern = r"^\+?[\d\s\-\.\(\)]{7,20}$"
    if re.match(pattern, cleaned):
        return {"valid": True, "description": "Valid phone number format."}
    return {
        "valid": False,
        "description": f"'{cleaned}' is not a valid phone number. Use digits, spaces, dashes, dots, or parentheses (7–20 chars).",
    }
