"""
MULTI_FIELD transformation — calculate_percentage
Computes (numerator / denominator) * 100, rounded to 2 decimal places.
Useful for deriving tax rates, discount percentages, completion ratios, etc.
Example: amount=25, total=200 → 12.50 (%)

Input params (in order):
  index 0 — decimal_numerator    (DECIMAL) : the part value
  index 1 — decimal_denominator  (DECIMAL) : the whole value

Output param (index 0): decimal_output (DECIMAL)

Returns: { "outputs": { "value": float } }
"""


def process(*args):
    raw_numerator = args[0]
    raw_denominator = args[1]

    try:
        numerator = float(str(raw_numerator).replace(",", ""))
    except (ValueError, TypeError):
        return {"outputs": {"value": None}}

    try:
        denominator = float(str(raw_denominator).replace(",", ""))
    except (ValueError, TypeError):
        return {"outputs": {"value": None}}

    if denominator == 0:
        return {"outputs": {"value": None}}

    result = round((numerator / denominator) * 100, 2)
    return {"outputs": {"value": result}}
