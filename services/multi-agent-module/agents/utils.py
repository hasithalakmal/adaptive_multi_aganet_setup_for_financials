"""Shared utilities for agent JSON extraction."""
import json
import re

_RETRY_NUDGE = (
    "\n\nIMPORTANT: your previous reply could not be parsed as JSON. "
    "Return ONLY a single compact JSON object — no prose, no markdown, no code fences."
)


def complete_json(llm, system_prompt: str, user_message: str, retries: int = 2):
    """Call the LLM and parse its JSON output, retrying with a corrective nudge on
    parse failure. Returns (last_response, parsed_dict). Raises ValueError if all
    attempts fail. The returned response is used by callers for token accounting."""
    last_err = None
    msg = user_message
    resp = None
    for attempt in range(retries + 1):
        resp = llm.complete(system_prompt, msg)
        try:
            return resp, extract_json(resp.text)
        except ValueError as e:
            last_err = e
            msg = user_message + _RETRY_NUDGE
    raise ValueError(str(last_err))


def extract_json(raw: str) -> dict:
    """Robustly extract JSON from an LLM response.

    Handles:
    - Pure JSON responses
    - <think>...</think> reasoning blocks (some models)
    - Markdown code fences (```json ... ```)
    - JSON embedded in surrounding prose
    """
    cleaned = re.sub(r"<think>[\s\S]*?</think>", "", raw, flags=re.IGNORECASE).strip()
    try:
        return json.loads(cleaned)
    except json.JSONDecodeError:
        pass
    match = re.search(r"```(?:json)?\s*([\s\S]+?)```", cleaned)
    if match:
        try:
            return json.loads(match.group(1).strip())
        except json.JSONDecodeError:
            pass
    match = re.search(r"(\{[\s\S]+\})", cleaned)
    if match:
        try:
            return json.loads(match.group(1))
        except json.JSONDecodeError:
            pass
    # Last resort: repair truncated JSON (model hit its output token cap mid-array)
    repaired = _repair_truncated_json(cleaned)
    if repaired is not None:
        return repaired
    raise ValueError(f"Could not extract JSON from response: {raw[:400]}")


def _repair_truncated_json(text: str):
    """Salvage a JSON object that was cut off mid-stream by trimming to the last
    complete '}' and closing any brackets still open. Returns a dict or None."""
    start = text.find("{")
    if start == -1:
        return None
    text = text[start:]
    last = text.rfind("}")
    if last == -1:
        return None
    candidate = text[:last + 1]

    # Walk the candidate to find brackets still open (ignoring string contents)
    stack = []
    in_str = False
    esc = False
    for ch in candidate:
        if esc:
            esc = False
            continue
        if ch == "\\":
            esc = True
            continue
        if ch == '"':
            in_str = not in_str
            continue
        if in_str:
            continue
        if ch in "{[":
            stack.append(ch)
        elif ch == "}":
            if stack and stack[-1] == "{":
                stack.pop()
        elif ch == "]":
            if stack and stack[-1] == "[":
                stack.pop()

    closers = {"{": "}", "[": "]"}
    for ch in reversed(stack):
        candidate += closers[ch]
    try:
        return json.loads(candidate)
    except json.JSONDecodeError:
        return None
