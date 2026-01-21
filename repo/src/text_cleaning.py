"""text_cleaning.py

Functions to clean and normalize raw text extracted from PDFs.
Handles header/footer removal and hyphenation fixing.
"""

from __future__ import annotations

import re

# Regex patterns for common header/footer noise in DR PDFs
HEADER_FOOTER_RXES = [
    re.compile(r"^Di[áa]rio da Rep[úu]blica", re.IGNORECASE),
    re.compile(r"^N\.?[ºo]\s+\d+", re.IGNORECASE),
    re.compile(r"^\s*P[áa]g\.?\s*\d+", re.IGNORECASE),
    re.compile(r"^\s*PARTE\s+[A-Z]", re.IGNORECASE),
]


def is_header_footer(line: str) -> bool:
    """
    Checks if a line looks like a header or footer.
    
    Args:
        line (str): The text line to check.
        
    Returns:
        bool: True if it matches header/footer patterns, False otherwise.
    """
    t = (line or "").strip()
    if not t:
        return False
    for rx in HEADER_FOOTER_RXES:
        if rx.search(t):
            return True
    
    # Also ignore short lines that are just numbers or separators
    if len(t) <= 8 and re.fullmatch(r"[\d./\-]+", t):
        return True
    return False


def fix_hyphenation(text: str) -> str:
    """
    Joins words split by hyphenation at line breaks.
    Example: "exem-\nplo" becomes "exemplo".
    
    Args:
        text (str): The raw text.
        
    Returns:
        str: Text with fixed hyphenation.
    """
    return re.sub(r"(\w)-\n(\w)", r"\1\2", text)


def normalize_spaces(text: str) -> str:
    """
    Collapses multiple spaces and ensures consistent paragraph breaks.
    
    Args:
        text (str): Input text.
        
    Returns:
        str: Normalized text.
    """
    text = re.sub(r"[ \t]+", " ", text)
    text = re.sub(r"\n{3,}", "\n\n", text)
    return text


def clean_text(raw: str) -> str:
    """
    Main cleaning pipeline: fix hyphens, remove headers/footers, normalize spaces.
    
    Args:
        raw (str): The raw text extracted from PDF.
        
    Returns:
        str: The cleaned text.
    """
    raw = fix_hyphenation(raw)
    lines = raw.splitlines()
    kept = [ln for ln in lines if not is_header_footer(ln)]
    out = "\n".join(kept)
    return normalize_spaces(out).strip()
