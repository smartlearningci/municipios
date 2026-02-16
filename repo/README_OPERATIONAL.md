# README OPERACIONAL -- Projeto DRE Municípios

Este documento destina-se à execução prática do sistema.

------------------------------------------------------------------------

# PASSO 1 -- Entrar no Projeto

    cd ~/Documentos/Alunos/SmartLearning/Projeto2026/municipios/repo

------------------------------------------------------------------------

# PASSO 2 -- Ativar Ambiente

    source venv/bin/activate

Confirmar:

    which python

Deve apontar para .../repo/venv/bin/python

------------------------------------------------------------------------

# PASSO 3 -- Descarregar Documentos

    python -m scripts.08_download_dre

Para testar apenas 5 registos:

Editar o script e usar:

    df.head(5)

------------------------------------------------------------------------

# PASSO 4 -- Executar Pipeline Completo

Ordem recomendada:

    python -m scripts.03_pdf_to_text
    python -m scripts.04_clean_text
    python -m scripts.05_split_and_classify
    python -m scripts.06_build_llm_inputs
    python -m scripts.07_run_ollama_extract

------------------------------------------------------------------------

# PASSO 5 -- Ver Logs

    tail -f logs_download_dre.log

------------------------------------------------------------------------

# ADICIONAR NOVOS DOCUMENTOS

1.  Atualizar raw_inputs/classificados_sim.csv

2.  Executar novamente:

    python -m scripts.08_download_dre

Duplicados são ignorados automaticamente.

------------------------------------------------------------------------

# LIMPEZA RÁPIDA

Apagar PDFs:

    find ../camaras -name "*.pdf" -delete

Apagar ficheiros intermédios:

    find ../camaras -name "*.txt" -delete
    find ../camaras -name "*.json" -delete

------------------------------------------------------------------------

# CHECKLIST RÁPIDO

1.  cd municipios/repo
2.  source venv/bin/activate
3.  python -m scripts.08_download_dre
4.  Executar pipeline
5.  Verificar logs

------------------------------------------------------------------------

Fim do README Operacional
