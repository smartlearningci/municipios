"""pdf_text.py

Wrapper around pdfminer.six to extract text from PDF files.
"""

from __future__ import annotations

from pdfminer.high_level import extract_text


def pdf_to_text(pdf_path: str) -> str:
    """
    Extracts raw text from a PDF file.
    
    Args:
        pdf_path (str): Path to the PDF file.
        
    Returns:
        str: The extracted text content.
    """
    return extract_text(pdf_path)
