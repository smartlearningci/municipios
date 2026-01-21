"""classifier.py

Provides logic to classify text blocks (articles) based on their content, especially the title.
It distinguishes between Global Structure blocks and Unit Article blocks.
"""

from __future__ import annotations

import re
from typing import Literal
from .splitter import Block

# Define possible classification types
Classification = Literal["GLOBAL_STRUCTURE", "UNIT_ARTICLE", "OTHER"]

# Keywords that suggest a block contains global organizational structure info
GLOBAL_KEYWORDS = [
    "modelo da estrutura orgânica",
    "modelo de estrutura orgânica",
    "modelo organizativo",
    "estrutura orgânica flexível",
    "estrutura nuclear",
    "identificação da estrutura",
    "organograma",
    "estrutura orgânica",
]

# Regex pattern to identify blocks that describe specific units
UNIT_PREFIX_RX = re.compile(
    r"^(divis[aã]o|departamento|servi[cç]o|servi[cç]o municipal|gabinete|unidade|n[úu]cleo|subunidade)\b",
    re.IGNORECASE,
)


def classify_block(block: Block) -> Classification:
    """
    Classifies a text block based on its title and first lines.
    
    Args:
        block (Block): The text block to classify.
        
    Returns:
        Classification: The determined classification (GLOBAL_STRUCTURE, UNIT_ARTICLE, or OTHER).
    """
    title = (block.title or "").strip().lower()
    first_lines = [ln.strip() for ln in block.text.splitlines() if ln.strip()]
    first = first_lines[0].lower() if first_lines else ""

    # Check for global structure keywords in title or first line
    if any(k in title for k in GLOBAL_KEYWORDS) or any(k in first for k in GLOBAL_KEYWORDS):
        return "GLOBAL_STRUCTURE"

    # Check for unit definitions in title or first line
    if UNIT_PREFIX_RX.match(block.title.strip()) or UNIT_PREFIX_RX.match(first):
        return "UNIT_ARTICLE"

    return "OTHER"
