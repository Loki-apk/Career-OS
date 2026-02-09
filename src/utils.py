import re
import json

def parse_json_safely(text):
    """Extracts JSON from markdown code blocks or raw text."""
    text = text.strip()
    match = re.search(r"```json\s*(\{.*?\})\s*```", text, re.DOTALL)
    if match: text = match.group(1)
    else:
        match = re.search(r"(\{.*\})", text, re.DOTALL)
        if match: text = match.group(1)
    try:
        return json.loads(text)
    except:
        return {}