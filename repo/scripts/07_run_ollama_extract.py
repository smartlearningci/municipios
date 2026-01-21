"""07_run_ollama_extract.py

Calls the Ollama API to extract the base structure from GLOBAL_STRUCTURE.txt.
Generates 'out/estrutura.json'.

Usage:
  python3 -m scripts.07_run_ollama_extract --municipio ABRANTES
"""

import argparse
import os

from src.io_utils import read_json, read_text, write_json
from src.ollama_client import build_lfm2_chat, ollama_generate, ollama_generate_plain
from src.json_utils import extract_json_object

# System prompt defining the extraction task for the LLM
SYSTEM_PROMPT = """Identify and extract information matching the following schema.
Return data as a JSON object. Missing data should be omitted.

municipality_name: Name of the municipality (e.g., "Município de Abrantes").
document_title: Title of the document or section, if present (e.g., "Modelo da estrutura orgânica", "Regulamento de Organização dos Serviços").
document_date: Approval/publication date found in the text (keep original format, e.g., "16 de novembro de 2022").
legal_references: Array of legal references mentioned (laws, decrees, articles).

organizational_units: Array of organisational unit objects.
  name: Exact official name in Portuguese as written in the text.
  unit_type: One of ["political_body", "division", "service", "office", "other"].
  parent_name: Name of the unit it reports to, only if clearly stated; otherwise omit.

Important extraction rules:
- Use only information present in the provided text; do not invent names.
- Preserve the order the units appear in the document.
- If the document contains an enumerated list (i), ii), iii) ...), extract ALL items in that list.
- Return ONLY valid JSON (no commentary, no markdown).
"""

def main():
    """Main function to run Ollama extraction."""
    ap = argparse.ArgumentParser()
    ap.add_argument("--municipio", required=True, help="Slug do município (ex.: ABRANTES)")
    ap.add_argument("--stream", action="store_true", help="Mostra output do modelo em tempo real")
    args = ap.parse_args()

    # Read configuration
    settings = read_json("config/settings.json")
    root = settings["root_data_dir"]

    # Construct paths
    muni = args.municipio.upper()
    gs_path = os.path.join(root, muni, "parteH", "work", "llm_inputs", "GLOBAL_STRUCTURE.txt")
    out_path = os.path.join(root, muni, "parteH", "out", "estrutura.json")

    # Verify input file
    if not os.path.exists(gs_path):
        raise SystemExit(f"ERRO: GLOBAL_STRUCTURE.txt não encontrado: {gs_path} (corre o script 06 primeiro)")

    text = read_text(gs_path)

    # Truncate text if necessary
    limit = int(settings.get("context_chars_limit", 120000))
    if len(text) > limit:
        text = text[:limit]

    prompt = build_lfm2_chat(SYSTEM_PROMPT, text)
    prompt = prompt.lstrip()
    prompt = prompt.rstrip()
    prompt = "\n"+ prompt + "\n"
    print("PROMPT:\n", prompt)
    debug_path = os.path.join(root, muni, "parteH", "work", "debug_prompt.txt")
    with open(debug_path, "w", encoding="utf-8") as f:
        f.write(prompt)
    print("[DEBUG] prompt guardada em:", debug_path)
    #raw = ollama_generate_plain(settings["ollama_url"], settings["ollama_model"], SYSTEM_PROMPT, prompt)
    # Generate response
    if args.stream:
        from src.ollama_client import ollama_generate_stream
        raw = ollama_generate_stream(settings["ollama_url"], settings["ollama_model"], prompt, print_stream=True)
    else:
        raw = ollama_generate(settings["ollama_url"], settings["ollama_model"], prompt)

    # Extract JSON and save
    obj = extract_json_object(raw)
    write_json(out_path, obj)

    print("[OK] estrutura.json criado:", out_path)

if __name__ == "__main__":
    main()
