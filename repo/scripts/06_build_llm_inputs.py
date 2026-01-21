"""06_build_llm_inputs.py

Creates input files for the LLM based on blocks.json.
Generates:
- work/llm_inputs/GLOBAL_STRUCTURE.txt
- work/llm_inputs/unit_blocks/*.txt

Usage:
  python3 -m scripts.06_build_llm_inputs --municipio ABRANTES
"""

import argparse
import os

from src.io_utils import read_json, ensure_dir, write_text


def main():
    """Main function to build LLM inputs."""
    ap = argparse.ArgumentParser()
    ap.add_argument("--municipio", required=True, help="Slug do município (ex.: ABRANTES)")
    args = ap.parse_args()

    # Read configuration
    settings = read_json("config/settings.json")
    root = settings["root_data_dir"]

    # Construct paths
    muni = args.municipio.upper()
    blocks_path = os.path.join(root, muni, "parteH", "work", "blocks.json")
    out_dir = os.path.join(root, muni, "parteH", "work", "llm_inputs")
    unit_dir = os.path.join(out_dir, "unit_blocks")

    # Verify blocks file
    if not os.path.exists(blocks_path):
        raise SystemExit(f"ERRO: blocks.json não encontrado: {blocks_path} (corre o script 05 primeiro)")

    # Read blocks
    data = read_json(blocks_path)
    blocks = data.get("blocks", [])

    # Ensure output directories exist
    ensure_dir(out_dir)
    ensure_dir(unit_dir)

    # Prepare GLOBAL_STRUCTURE inputs
    global_blocks = [b for b in blocks if b.get("classification") == "GLOBAL_STRUCTURE"]
    gs_text = "\n\n".join(b["text"] for b in global_blocks).strip()
    write_text(os.path.join(out_dir, "GLOBAL_STRUCTURE.txt"), gs_text)

    # Prepare UNIT_ARTICLE inputs
    unit_blocks = [b for b in blocks if b.get("classification") == "UNIT_ARTICLE"]
    for b in unit_blocks:
        fn = f"{b['block_id']}.txt"
        write_text(os.path.join(unit_dir, fn), b["text"])

    print("[OK] GLOBAL_STRUCTURE.txt criado em:", os.path.join(out_dir, "GLOBAL_STRUCTURE.txt"))
    print("[OK] unit_blocks:", len(unit_blocks), "ficheiros em", unit_dir)


if __name__ == "__main__":
    main()
