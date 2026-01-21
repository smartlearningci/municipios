# Municipios Pipeline – SMART LEARNING

Pipeline para organização de documentos institucionais (Diário da República, regulamentos, organogramas)
por município, com vista à extração estruturada de informação (JSON / CSV / Excel) para apoio a projetos
de formação, marketing institucional e prospeção (Câmaras Municipais, Juntas, entidades públicas).

---

## Objetivo do Projeto

1. Importar um ficheiro Excel com a lista completa de Câmaras Municipais.
2. Criar automaticamente uma estrutura de pastas organizada por município.
3. Armazenar documentos oficiais (PDF) por município.
4. Processar documentos:
   - PDF → texto
   - limpeza
   - divisão por artigos
   - identificação das partes relevantes
5. Extrair estrutura orgânica em JSON via LLM (Ollama + LFM2).
6. Consolidar dados em CSV / Excel para uso comercial e institucional.

---

## Estrutura Geral de Pastas

A pasta **`repo/`** contém apenas código (vai para GitHub).  
Os dados ficam fora do repositório.

```
/home/eduardo/municipios/
│
├── repo/            # código (GitHub)
│   ├── scripts/
│   ├── src/
│   ├── config/
│   ├── requirements.txt
│   └── README.md
│
├── camaras/         # dados por município (NÃO versionado)
│   └── ABRANTES/
│       └── parteH/
│           ├── docs/    # PDFs originais
│           ├── work/    # texto, blocos, inputs LLM
│           └── out/     # JSON final, CSV municipais
│
├── inbox/           # downloads temporários
└── export/          # CSV/XLSX consolidados
```

---

## Pré-requisitos

- Ubuntu 22.04
- Python 3.11+
- Ollama a correr localmente (para fases posteriores)
- Modelo recomendado:
  - `LFM2-350M-Extract-Q4_K_M.gguf`

---

## Instalação

```bash
cd /home/eduardo/municipios/repo

python3 -m venv venv
source venv/bin/activate

pip install -r requirements.txt
```

---

## Configuração

Editar o ficheiro:

```
config/settings.json
```

Exemplo:

```json
{
  "root_data_dir": "/home/eduardo/municipios/camaras",
  "inbox_dir": "/home/eduardo/municipios/inbox",
  "export_dir": "/home/eduardo/municipios/export",

  "ollama_url": "http://localhost:11434/api/generate",
  "ollama_model": "LFM2-350M-Extract-Q4_K_M.gguf:latest",

  "context_chars_limit": 120000
}
```

---

## Execução – Criação da Estrutura Inicial

### 0) Inicializar pastas base

```bash
python3 -m scripts.00_bootstrap
```

Cria/valida:
- `camaras/`
- `inbox/`
- `export/`

---

### 1) Importar o Excel com as Câmaras

```bash
python3 -m scripts.01_import_excel   --xlsx "/home/eduardo/municipios/contactos presidente CM 28112025.xlsx"
```

Gera em `export/`:
- `municipios_master.csv`
- `municipios_lista.txt`
- `municipios_lista_slug.txt`

> O script deteta automaticamente a linha de cabeçalhos e a coluna “Município”.

---

### 2) Criar pastas por município

```bash
python3 -m scripts.02_create_municipality_folders
```

Resultado:

```
camaras/<MUNICIPIO>/parteH/docs
camaras/<MUNICIPIO>/parteH/work
camaras/<MUNICIPIO>/parteH/out
```

---

## Utilização dos Documentos

Colocar os PDFs oficiais em:

```
camaras/<MUNICIPIO>/parteH/docs/
```

Exemplo:

```
camaras/ABRANTES/parteH/docs/0027400313.pdf
```

---

## Pipeline Seguinte

Ordem típica por município:

1. `python3 -m scripts.03_pdf_to_text --municipio ABRANTES --pdf 0027400313.pdf`
2. `python3 -m scripts.04_clean_text --municipio ABRANTES`
3. `python3 -m scripts.05_split_and_classify --municipio ABRANTES`
4. `python3 -m scripts.06_build_llm_inputs --municipio ABRANTES`
5. `python3 -m scripts.07_run_ollama_extract --municipio ABRANTES`

---

## Boas Práticas

- Nunca versionar a pasta `camaras/`
- Executar scripts sempre com:
  ```bash
  python3 -m scripts.NOME
  ```
- Confirmar que existem:
  - `scripts/__init__.py`
  - `src/__init__.py`
