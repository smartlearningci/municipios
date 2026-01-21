"""io_utils.py

Utility functions for file I/O operations (JSON and text).
"""

import json
import os
from typing import Any

def ensure_dir(path: str) -> None:
    """
    Ensure that the directory exists. create it if it doesn't.
    
    Args:
        path (str): The directory path to check/create.
    """
    os.makedirs(path, exist_ok=True)

def read_json(path: str) -> Any:
    """
    Read a JSON file and return its content.
    
    Args:
        path (str): Path to the JSON file.
        
    Returns:
        Any: The parsed JSON content.
    """
    with open(path, "r", encoding="utf-8") as f:
        return json.load(f)

def write_json(path: str, obj: Any) -> None:
    """
    Write an object to a JSON file. Creates parent directories if needed.
    
    Args:
        path (str): Path to the output JSON file.
        obj (Any): The object to serialize.
    """
    ensure_dir(os.path.dirname(path))
    with open(path, "w", encoding="utf-8") as f:
        json.dump(obj, f, ensure_ascii=False, indent=2)

def write_text(path: str, content: str) -> None:
    """
    Write string content to a text file. Creates parent directories if needed.
    
    Args:
        path (str): Path to the output text file.
        content (str): The string content to write.
    """
    ensure_dir(os.path.dirname(path))
    with open(path, "w", encoding="utf-8") as f:
        f.write(content)

def read_text(path: str) -> str:
    """
    Read content from a text file.
    
    Args:
        path (str): Path to the text file.
        
    Returns:
        str: The content of the file.
    """
    with open(path, "r", encoding="utf-8") as f:
        return f.read()
