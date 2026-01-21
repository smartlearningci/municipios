"""json_utils.py

Utilities for handling JSON string extraction, typically from LLM outputs.
"""

from __future__ import annotations

import json
from typing import Any, Dict


def extract_json_object(text: str) -> Dict[str, Any]:
    """
    Extracts the first valid JSON object from a string.
    Useful for parsing LLM responses that might contain extra text.
    
    Args:
        text (str): The input string containing a JSON object.
        
    Returns:
        Dict[str, Any]: The parsed JSON object.
        
    Raises:
        ValueError: If no JSON object key delimiters are found.
    """
    start = text.find("{")
    end = text.rfind("}")
    if start == -1 or end == -1:
        raise ValueError("Não encontrei JSON na resposta do modelo.")
    return json.loads(text[start : end + 1])
