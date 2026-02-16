# README TÉCNICO -- Projeto DRE Municípios

## 1. Objetivo do Sistema

Este sistema automatiza:

1.  Download de documentos do Diário da República (DRE)
2.  Organização por município
3.  Conversão PDF → texto
4.  Limpeza e segmentação
5.  Preparação de inputs para LLM
6.  Extração estruturada de dados organizacionais

O foco principal é a extração da estrutura organizacional das câmaras
municipais.

------------------------------------------------------------------------

## 2. Arquitetura do Projeto

Estrutura base:

Projeto2026/ └── municipios/ ├── camaras/ │ └── `<MUNICIPIO>`{=html}/ │
└── parteH/ │ ├── docs/ │ ├── work/ │ └── out/ ├── raw_inputs/ ├── repo/
│ ├── scripts/ │ ├── src/ │ ├── config/ │ ├── requirements.txt │ └──
venv/

------------------------------------------------------------------------

## 3. Componentes Técnicos

### 3.1 Scripts

-   00_bootstrap.py -- Inicialização de estrutura
-   03_pdf_to_text.py -- Conversão PDF para texto (pdfminer)
-   04_clean_text.py -- Limpeza de ruído textual
-   05_split_and_classify.py -- Segmentação
-   06_build_llm_inputs.py -- Construção de prompts
-   07_run_ollama_extract.py -- Execução LLM
-   08_download_dre.py -- Download automático via redirect HTTP

------------------------------------------------------------------------

## 4. Dependências

Geridas via requirements.txt.

Instalação:

    python3 -m venv venv
    source venv/bin/activate
    pip install -r requirements.txt

------------------------------------------------------------------------

## 5. Estratégia de Download

O sistema faz GET ao link do DRE. O servidor redireciona automaticamente
para:

    https://files.diariodarepublica.pt/...pdf

O requests segue automaticamente o redirect. Validação por Content-Type.

------------------------------------------------------------------------

## 6. Execução como Módulo

Executar sempre:

    python -m scripts.nome_do_script

Nunca executar diretamente o ficheiro .py.

------------------------------------------------------------------------

## 7. Logging

Os logs são guardados em:

    logs_download_dre.log

Formato: timestamp \| nível \| mensagem

------------------------------------------------------------------------

## 8. Recuperação de Ambiente

Para reinstalar:

    rm -rf venv
    python3 -m venv venv
    source venv/bin/activate
    pip install -r requirements.txt

------------------------------------------------------------------------

## 9. Boas Práticas

-   Nunca usar o ambiente Anaconda (base)
-   Verificar sempre: which python
-   Nunca alterar manualmente slugs de municípios
-   Manter estrutura de pastas intacta

------------------------------------------------------------------------

Fim do README Técnico
