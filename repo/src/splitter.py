"""splitter.py

Logic to split the cleaned text into individual articles (blocks).
"""

from __future__ import annotations

import re
from dataclasses import dataclass
from typing import List, Optional

# Regex to identify the start of an article (e.g., "Artigo 1.º" or "Artigo 10º")
ARTIGO_RX = re.compile(r"^Artigo\s+(\d+)\.?\s*º", re.IGNORECASE)


@dataclass
class Block:
    """
    Represents a text block corresponding to an Article.
    """
    block_id: str          # Unique ID e.g. "A001"
    article_number: str    # The article number extracted
    raw_title_line: str    # The exact line "Artigo X.º"
    title: str             # The title/heading following the article number
    text: str              # The full text content of the block


def split_by_articles(cleaned_text: str) -> List[Block]:
    """
    Splits the full text into a list of Blocks based on article headers.
    
    Args:
        cleaned_text (str): The full text of the document.
        
    Returns:
        List[Block]: A list of extracted text blocks.
    """
    lines = cleaned_text.splitlines()
    blocks: List[Block] = []

    current_num: Optional[str] = None
    current_title_line: str = ""
    current_title: str = ""
    current_body_lines: List[str] = []

    def flush() -> None:
        """Saves the current accumulated block to the list."""
        nonlocal current_num, current_title_line, current_title, current_body_lines
        if current_num is None:
            return
        body = "\n".join(current_body_lines).strip()
        block_id = f"A{int(current_num):03d}"
        full = (current_title_line + "\n" + current_title + "\n\n" + body).strip()
        blocks.append(Block(block_id, current_num, current_title_line, current_title, full))
        
        # Reset state
        current_num = None
        current_title_line = ""
        current_title = ""
        current_body_lines = []

    i = 0
    while i < len(lines):
        line = lines[i]
        m = ARTIGO_RX.match(line.strip())
        if m:
            # Found a new article start, flush previous one
            flush()
            current_num = m.group(1)
            current_title_line = line.strip()

            # Look ahead for the title (next non-empty line)
            title = ""
            j = i + 1
            while j < len(lines):
                cand = lines[j].strip()
                if cand:
                    title = cand
                    break
                j += 1
            current_title = title
            i += 1
            continue

        # Accumulate body lines if we are inside an article
        if current_num is not None:
            current_body_lines.append(line)
        i += 1

    # Flush the last block
    flush()
    return blocks
