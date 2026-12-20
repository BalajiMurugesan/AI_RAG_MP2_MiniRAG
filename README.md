# AI_RAG_MP2_MiniRAG

Mini Project 2 (Week 9) — an end-to-end Mini RAG build over a small Sherlock Holmes corpus.

Pipeline: **load corpus -> chunk -> embed -> store in Qdrant -> retrieve -> generate grounded answer**.

## Repository structure

```text
.
├── README.md
├── mp2_reflection.md
└── learner/
    ├── mp2_rag.py                  # Main RAG script (ingest / ask / validate)
    ├── mp2_rag_starter.ipynb       # Notebook version / scratchpad
    ├── requirements.txt            # Python dependencies
    ├── .env.example                # Environment variable template
    ├── MP2_FAQ.md                  # FAQ / troubleshooting
    ├── corpus/                     # Sherlock Holmes story text files
    │   ├── 01_red_headed_league.txt
    │   ├── 02_speckled_band.txt
    │   ├── 03_blue_carbuncle.txt
    │   ├── 04_engineers_thumb.txt
    │   └── 05_scandal_in_bohemia.txt
    └── data/
        ├── predefined_questions.jsonl
        └── learner_questions.jsonl
```

## Prerequisites

- Python 3.10+ (3.11 recommended)
- An OpenAI API key
- A Qdrant instance (Qdrant Cloud free tier or local Docker)

## 1) Setup

Run these commands from the repo root:

```bash
cd learner

# Create and activate a virtual environment
python3 -m venv .venv
source .venv/bin/activate        # macOS/Linux
# .venv\Scripts\activate         # Windows (PowerShell)

# Install project dependencies
python -m pip install --upgrade pip
python -m pip install -r requirements.txt

# Extra packages used by mp2_rag.py (chunking/tokenization utilities)
python -m pip install docling docling-core tiktoken pandas
```

> If you see a Docling/Pydantic import error like `AttributeError: force_full_page_ocr`,
> it usually means incompatible/mixed `docling` and `pydantic` packages. Reinstall compatible versions in the same environment:
>
> ```bash
> python -m pip uninstall -y docling docling-core docling-ibm-models docling-parse
> python -m pip install --upgrade "pydantic>=2.10,<3" "docling>=2.15,<3" "docling-core>=2.15,<3"
> ```

## 2) Configure environment variables

Create your `.env` from the template:

```bash
cd learner
cp .env.example .env
```

Edit `learner/.env` and set your real values:

```bash
export OPENAI_API_KEY="sk-..."
export QDRANT_URL="https://YOUR-CLUSTER-ID.qdrant.io:6333"
export QDRANT_API_KEY="YOUR-QDRANT-API-KEY"
```

Load the variables into your shell before running the script:

```bash
source .env
```

Notes:
- The `.env.example` uses `export ...` lines, so `source .env` works.
- Do **not** commit your real `.env` (it is ignored by `.gitignore`).
- For local Qdrant (Docker):

```bash
docker run -p 6333:6333 -v $(pwd)/qdrant_storage:/qdrant/storage qdrant/qdrant
```

Then set:

```bash
export QDRANT_URL="http://localhost:6333"
unset QDRANT_API_KEY
```

## 3) Run the program

Run from the `learner/` directory (the script uses paths relative to itself).

### Ingest the corpus (build/rebuild Qdrant collection)

```bash
python mp2_rag.py ingest
```

This loads `corpus/*.txt`, chunks the documents, creates embeddings, and upserts them into Qdrant.

### Ask questions interactively

```bash
python mp2_rag.py ask
```

Type a question at the `?` prompt. Press Enter on an empty line (or Ctrl-C) to exit.

### Validate against predefined questions

```bash
python mp2_rag.py validate
```

This runs the questions in `data/predefined_questions.jsonl` and reports source/fact matches.
If `data/learner_questions.jsonl` contains your own questions (not the placeholder), it validates those too.

## 4) Expected workflow

1. `source .env`
2. `python mp2_rag.py ingest` (run once, or whenever you change chunking/corpus/collection settings)
3. `python mp2_rag.py validate`
4. `python mp2_rag.py ask`

## Configuration (in `learner/mp2_rag.py`)

Key settings near the top of `mp2_rag.py`:

- `COLLECTION_NAME` — Qdrant collection name
- `EMBEDDING_MODEL` / `EMBEDDING_DIM` — embedding model and vector size
- `CHAT_MODEL` — chat model used for answer generation
- `TARGET_CHUNK_SIZE` / `CHUNK_OVERLAP` — chunking parameters

If you change the embedding model/dimension, re-run `python mp2_rag.py ingest` to recreate the collection with the matching vector size.

## Troubleshooting

- **`ModuleNotFoundError: No module named 'qdrant_client'`**: install deps in the active environment (`python -m pip install -r requirements.txt`) and make sure `python` points to that env (`which python`).
- **`qdrant-client` / import name confusion**: the package is `qdrant-client`, but the Python import is `qdrant_client`.
- **Docling `ValidationError` (input should be `DoclingDocument`, got `str`)**: pass a `DoclingDocument` to the chunker (`chunker.chunk(dl_doc=...)`), not a raw string.
- **No/poor answers**: confirm ingestion completed, check the retrieved chunk text, and try a larger `k` during retrieval/validation.
- **Secrets**: keep API keys in `learner/.env`; never commit `.env`.

## Reflection

See `mp2_reflection.md` for the project reflection/observations.
