"""names.py

Utilities for string normalization and slugification, specifically for municipality names.
"""

import re
import unicodedata

def slug_municipio(nome: str) -> str:
    """
    Converte um nome de município em um slug padronizado.
    Exemplo: 'Vila Franca de Xira' -> 'VILA-FRANCA-DE-XIRA'
    
    Remove acentos, caracteres especiais e converte para maiúsculas.
    
    Args:
        nome (str): O nome do município.
        
    Returns:
        str: O slug gerado ou "SEM-NOME" se a entrada for vazia.
    """
    s = (nome or "").strip().upper()
    s = unicodedata.normalize("NFKD", s)
    s = "".join(c for c in s if not unicodedata.combining(c))
    s = re.sub(r"[^A-Z0-9]+", "-", s).strip("-")
    return s or "SEM-NOME"
