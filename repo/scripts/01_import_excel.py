"""
Script to import municipality data from an Excel file.

This script reads an Excel file containing municipality contacts, identifies the
header row and the municipality column, and exports the data to a CSV master file
and text lists of municipalities and their slugs.
"""

import argparse
import csv
import re
from openpyxl import load_workbook
from src.io_utils import read_json, ensure_dir
from src.names import slug_municipio


def norm_header(s: str) -> str:
    """
    Normaliza cabeçalhos para comparação (maiúsculas, sem espaços extras).
    
    Args:
        s (str): O cabeçalho original.
        
    Returns:
        str: O cabeçalho normalizado.
    """
    s = (s or "").strip()
    s = re.sub(r"\s+", " ", s)
    return s


def looks_like_municipio_header(s: str) -> bool:
    """
    Verifica se uma string parece ser o cabeçalho da coluna de município.
    Aceita variantes: MUNICÍPIO / MUNICIPIO / Município / etc.
    
    Args:
        s (str): A string a verificar.
        
    Returns:
        bool: True se parecer ser o cabeçalho de município, False caso contrário.
    """
    if not s:
        return False
    t = s.strip().lower()
    t = t.replace("í", "i")  # normaliza acento mais comum
    return "municip" in t   # apanha municipio/municipio(s)


def find_header_row(ws, scan_rows: int = 50) -> int:
    """
    Procura a linha de cabeçalhos nas primeiras N linhas.
    Critério: a linha contém uma célula cujo texto parece 'MUNICIPIO/MUNICÍPIO'.
    
    Args:
        ws: A worksheet do openpyxl.
        scan_rows (int): Número máximo de linhas a verificar.
        
    Returns:
        int: O número da linha (1-based) onde os cabeçalhos foram encontrados.
        
    Raises:
        SystemExit: Se não for possível detetar a linha de cabeçalhos.
    """
    max_r = min(scan_rows, ws.max_row)
    for r in range(1, max_r + 1):
        values = [norm_header(c.value) for c in ws[r]]
        if any(looks_like_municipio_header(v) for v in values):
            return r
    raise SystemExit("ERRO: não consegui detetar automaticamente a linha de cabeçalhos.")


def pick_municipio_column(headers):
    """
    Encontra qual header é o da coluna município.
    
    Args:
        headers (list): Lista de cabeçalhos normalizados.
        
    Returns:
        str: O cabeçalho correspondente à coluna de município.
        
    Raises:
        SystemExit: Se a coluna de município não for identificada.
    """
    for h in headers:
        if looks_like_municipio_header(h):
            return h
    raise SystemExit("ERRO: detetei cabeçalhos, mas não identifiquei a coluna do município.")


def main():
    """Main function to execute the import process."""
    ap = argparse.ArgumentParser()
    ap.add_argument("--xlsx", required=True, help="Caminho para o Excel")
    ap.add_argument("--sheet", default=None, help="Nome da sheet (opcional). Se vazio usa a primeira.")
    ap.add_argument("--scan-rows", type=int, default=50, help="Quantas linhas iniciais procurar por cabeçalhos.")
    args = ap.parse_args()

    # Read configuration
    settings = read_json("config/settings.json")
    export_dir = settings["export_dir"]
    ensure_dir(export_dir)

    # Load workbook and sheet
    wb = load_workbook(args.xlsx, data_only=True)
    ws = wb[args.sheet] if args.sheet else wb.worksheets[0]

    # Detect header row
    header_row = find_header_row(ws, scan_rows=args.scan_rows)

    # Ler cabeçalhos dessa linha
    headers = [norm_header(c.value) for c in ws[header_row]]
    # remover colunas vazias no fim (muito comum)
    while headers and headers[-1] == "":
        headers.pop()

    # Identify municipality column
    municipio_col = pick_municipio_column(headers)

    out_csv = f"{export_dir}/municipios_master.csv"
    out_lista = f"{export_dir}/municipios_lista.txt"
    out_slug = f"{export_dir}/municipios_lista_slug.txt"

    municipios = set()

    # Write to CSV
    with open(out_csv, "w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=headers, delimiter=";")
        w.writeheader()

        # ler dados a partir da linha seguinte aos cabeçalhos
        for row in ws.iter_rows(min_row=header_row + 1, values_only=True):
            # construir registo com o mesmo nº de colunas dos cabeçalhos
            rec = {}
            for i, h in enumerate(headers):
                v = row[i] if i < len(row) else ""
                rec[h] = "" if v is None else str(v).strip()

            m = rec.get(municipio_col, "").strip()
            if m:
                municipios.add(m)

            w.writerow(rec)

    # Export list of municipalities
    with open(out_lista, "w", encoding="utf-8") as f:
        for m in sorted(municipios):
            f.write(m + "\n")

    # Export list of slugs
    with open(out_slug, "w", encoding="utf-8") as f:
        for m in sorted(municipios):
            f.write(slug_municipio(m) + "\n")

    print("[OK] Cabeçalhos detetados na linha:", header_row)
    print("[OK] Coluna município:", municipio_col)
    print("[OK] Export master:", out_csv)
    print("[OK] Lista municípios:", out_lista)
    print("[OK] Lista slugs:", out_slug)
    print("[OK] Total municípios:", len(municipios))


if __name__ == "__main__":
    main()

