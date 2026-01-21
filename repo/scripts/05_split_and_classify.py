"""05_split_and_classify.py

Splits the clean text into articles and classifies the blocks.
Generates 'work/blocks.json'.

Usage:
  python3 -m scripts.05_split_and_classify --municipio ABRANTES
"""

import argparse
import os

from src.io_utils import read_json, read_text, write_json
from src.splitter import split_by_articles
from src.classifier import classify_block


def main():
    """Main function to split and classify text blocks."""
    ap = argparse.ArgumentParser()
    ap.add_argument("--municipio", required=True, help="Slug do município (ex.: ABRANTES)")
    args = ap.parse_args()

    # Read configuration
    settings = read_json("config/settings.json")
    root = settings["root_data_dir"]

    # Construct paths
    muni = args.municipio.upper()
    clean_path = os.path.join(root, muni, "parteH", "work", "clean.txt")
    blocks_path = os.path.join(root, muni, "parteH", "work", "blocks.json")

    # Verify input file
    if not os.path.exists(clean_path):
        raise SystemExit(f"ERRO: clean.txt não encontrado: {clean_path} (corre o script 04 primeiro)")

    # Read and split text
    cleaned = read_text(clean_path)
    blocks = split_by_articles(cleaned)

    # Classify blocks and build output list
    out = []
    for b in blocks:
        out.append({
            "block_id": b.block_id,
            "article_number": b.article_number,
            "title": b.title,
            "classification": classify_block(b),
            "text": b.text,
        })

    # Save to JSON
    write_json(blocks_path, {"municipio": muni, "blocks": out})
    print("[OK] blocks.json criado:", blocks_path)
    print("[OK] Total blocos:", len(out))


if __name__ == "__main__":
    main()
