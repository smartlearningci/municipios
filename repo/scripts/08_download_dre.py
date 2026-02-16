#!/usr/bin/env python3

import time
import logging
from pathlib import Path
from urllib.parse import urlparse

import pandas as pd
import requests

from src.names import slug_municipio


# =====================================================
# CONFIGURAÇÃO
# =====================================================

PROJECT_ROOT = Path(__file__).resolve().parent.parent.parent

CAMARAS_DIR = PROJECT_ROOT / "camaras"
CSV_PATH = PROJECT_ROOT / "raw_inputs" / "classificados_sim.csv"
LOG_FILE = PROJECT_ROOT / "repo" / "logs_download_dre.log"

TIMEOUT = 60
SLEEP_SECONDS = 0.4


# =====================================================
# LOGGING
# =====================================================

logging.basicConfig(
    filename=LOG_FILE,
    level=logging.INFO,
    format="%(asctime)s | %(levelname)s | %(message)s"
)

logging.info("===== INÍCIO DO DOWNLOAD DRE =====")


# =====================================================
# DOWNLOAD
# =====================================================

def download_pdf_from_link(link: str, destination_dir: Path):

    try:
        response = requests.get(link, stream=True, timeout=TIMEOUT)
        response.raise_for_status()

        content_type = response.headers.get("Content-Type", "")

        if "pdf" not in content_type.lower():
            logging.warning(f"Link não devolveu PDF: {link}")
            print(f"[WARNING] Não é PDF: {link}")
            return False

        # Nome final após redirect
        final_url = response.url
        filename = Path(urlparse(final_url).path).name

        destination = destination_dir / filename
        destination.parent.mkdir(parents=True, exist_ok=True)

        if destination.exists() and destination.stat().st_size > 0:
            logging.info(f"SKIP já existe: {destination}")
            print(f"[SKIP] {destination}")
            return True

        with open(destination, "wb") as f:
            for chunk in response.iter_content(1024 * 64):
                if chunk:
                    f.write(chunk)

        logging.info(f"OK download: {destination}")
        print(f"[OK] {destination}")
        return True

    except Exception as e:
        logging.error(f"Erro no download {link} | {e}")
        print(f"[ERROR] {link}")
        return False


# =====================================================
# MAIN
# =====================================================

def main():

    if not CSV_PATH.exists():
        raise FileNotFoundError(f"CSV não encontrado: {CSV_PATH}")

    df = pd.read_csv(CSV_PATH)

    total = len(df)
    success = 0
    fail = 0

    logging.info(f"Total registos no CSV: {total}")

    # Para teste inicial:
    # for i, row in df.head(10).iterrows():
    for i, row in df.iterrows():

        municipio = str(row["municipio"]).strip()
        link = str(row["link_dre"]).strip()

        slug = slug_municipio(municipio)
        docs_dir = CAMARAS_DIR / slug / "parteH" / "docs"

        ok = download_pdf_from_link(link, docs_dir)

        if ok:
            success += 1
        else:
            fail += 1

        time.sleep(SLEEP_SECONDS)

        if (i + 1) % 50 == 0:
            print(f"[PROGRESSO] {i+1}/{total}")

    logging.info(f"FIM | sucesso={success} | falhas={fail}")

    print("\n=== FIM ===")
    print(f"Total: {total}")
    print(f"Sucesso: {success}")
    print(f"Falhas: {fail}")


if __name__ == "__main__":
    main()
