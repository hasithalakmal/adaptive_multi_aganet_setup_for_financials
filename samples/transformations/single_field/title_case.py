"""
SINGLE_FIELD transformation — title_case
Converts a string to Title Case (first letter of each word capitalised).
"john smith" → "John Smith"
"ACME CORP PTY LTD" → "Acme Corp Pty Ltd"

Input param  (index 0): text_input   (TEXT)
Output param (index 0): text_output  (TEXT)

Returns: { "outputs": { "value": str } }
"""


def process(*args):
    value = args[0]
    if value is None or str(value).strip() == "":
        return {"outputs": {"value": None}}
    return {"outputs": {"value": str(value).strip().title()}}
