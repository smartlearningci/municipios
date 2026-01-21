"""03_pdf_to_text.py

Extracts text from a PDF file located in the 'docs' directory of a municipality
and saves the raw text to 'work/raw.txt'.

Usage:
  python3 -m scripts.03_pdf_to_text --municipio ABRANTES --pdf 0027400313.pdf
"""

import argparse
import os

from src.io_utils import read_json, write_text
from src.pdf_text import pdf_to_text


def main():
    """Main function to extract text from PDF."""
    ap = argparse.ArgumentParser()
    ap.add_argument("--municipio", required=True, help="Slug do município (ex.: ABRANTES)")
    ap.add_argument("--pdf", required=True, help="Nome do PDF dentro de docs/ (ex.: 0027400313.pdf)")
    args = ap.parse_args()

    # Read settings
    settings = read_json("config/settings.json")
    root = settings["root_data_dir"]

    # Construct paths
    muni = args.municipio.upper()
    pdf_path = os.path.join(root, muni, "parteH", "docs", args.pdf)
    out_path = os.path.join(root, muni, "parteH", "work", "raw.txt")

    # Verify PDF existence
    if not os.path.exists(pdf_path):
        raise SystemExit(f"ERRO: PDF não encontrado: {pdf_path}")

    # Extract text and save to file
    raw = pdf_to_text(pdf_path)
    write_text(out_path, raw)
    print("[OK] raw.txt criado:", out_path)


if __name__ == "__main__":
    main()
