"""04_clean_text.py

Cleans the extracted text (Diário da República) and saves it to 'work/clean.txt'.
The cleaning process involves removing header/footers and other noise.

Usage:
  python3 -m scripts.04_clean_text --municipio ABRANTES
"""

import argparse
import os

from src.io_utils import read_json, read_text, write_text
from src.text_cleaning import clean_text


def main():
    """Main function to clean the extracted text."""
    ap = argparse.ArgumentParser()
    ap.add_argument("--municipio", required=True, help="Slug do município (ex.: ABRANTES)")
    args = ap.parse_args()

    # Read configuration
    settings = read_json("config/settings.json")
    root = settings["root_data_dir"]

    # Construct paths
    muni = args.municipio.upper()
    raw_path = os.path.join(root, muni, "parteH", "work", "raw.txt")
    clean_path = os.path.join(root, muni, "parteH", "work", "clean.txt")

    # Verify input file existence
    if not os.path.exists(raw_path):
        raise SystemExit(f"ERRO: raw.txt não encontrado: {raw_path} (corre o script 03 primeiro)")

    # Read, clean and save text
    raw = read_text(raw_path)
    cleaned = clean_text(raw)
    write_text(clean_path, cleaned)
    print("[OK] clean.txt criado:", clean_path)


if __name__ == "__main__":
    main()
