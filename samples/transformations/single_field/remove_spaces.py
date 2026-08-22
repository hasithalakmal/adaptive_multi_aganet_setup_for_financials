"""
SINGLE_FIELD transformation — remove_spaces
Removes ALL spaces (leading, trailing, and internal) from a string value.
Useful for normalising codes, IDs, and reference numbers.
"INV 00 123" → "INV00123"
" A B C " → "ABC"

Input param  (index 0): text_input   (TEXT)
Output param (index 0): text_output  (TEXT)

Returns: { "outputs": { "value": str } }
"""


def process(*args):
    value = args[0]
    if value is None or str(value).strip() == "":
        return {"outputs": {"value": None}}
    return {"outputs": {"value": str(value).replace(" ", "")}}
