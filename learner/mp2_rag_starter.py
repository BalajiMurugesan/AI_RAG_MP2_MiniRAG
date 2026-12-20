"""MP2 · Mini-RAG — Starter Template
====================================

You'll build a complete RAG pipeline over the Sherlock Holmes corpus in this
file. Fill in every TODO. The reference solution is ~250 lines, but yours can
be shorter or longer — what matters is that it works end-to-end.

Pipeline you're building:
    corpus/*.txt  →  chunks  →  embeddings  →  Qdrant
                                                  ↓
                              question  →  retrieve  →  answer + citations

Run sequence (once you've filled in the TODOs):
    pip install -r requirements.txt
    source .env                 # exports your OpenAI + Qdrant credentials
    python mp2_rag.py ingest    # builds the collection (run once)
    python mp2_rag.py ask       # interactive Q&A loop
    python mp2_rag.py validate  # runs against data/predefined_questions.jsonl

Tip: get the CORE pipeline working FIRST (Steps 1-7 below), THEN come back to
polish and add your 3 questions. Don't try to perfect each step before moving
on — you'll learn more from a rough end-to-end loop than a polished half.
"""
from __future__ import annotations

import json
import os
import re
import sys
import time
import uuid
import logging
from pathlib import Path
from typing import Any
import pandas as pd
import tiktoken

from openai import OpenAI

from qdrant_client import QdrantClient
from qdrant_client.models import Distance, PointStruct, VectorParams

from docling.chunking import HybridChunker
from docling_core.transforms.chunker.tokenizer.openai import OpenAITokenizer
from docling.document_converter import DocumentConverter
from docling.datamodel.base_models import DocumentStream

from io import BytesIO

from dotenv import load_dotenv
load_dotenv()

docs = []
questions = {}

# ─── Configuration ──────────────────────────────────────────────────────

CORPUS_DIR        = Path(__file__).parent / "corpus"
DATA_DIR          = Path(__file__).parent / "data"
COLLECTION_NAME   = "mp2_sherlock"
EMBEDDING_MODEL   = "text-embedding-3-small"
EMBEDDING_DIM     = 1536
CHAT_MODEL        = "gpt-4o-mini"
TARGET_CHUNK_SIZE = 500   # characters
CHUNK_OVERLAP     = 80    # characters

openai = OpenAI()
qdrant = QdrantClient(
    url=os.environ["QDRANT_URL"],
    api_key=os.environ.get("QDRANT_API_KEY"),
)
encoding = tiktoken.encoding_for_model(EMBEDDING_MODEL)
tokenizer = OpenAITokenizer(tokenizer=encoding, max_tokens=300)

# ---- Logger Configuration -------------
# Configure structured console logging for Jupyter
logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s | %(levelname)s | %(name)s | %(message)s",
    datefmt="%Y-%m-%d %H:%M:%S",
    handlers=[logging.StreamHandler(sys.stdout)],
    force=True,
)
# Reduce noisy HTTP client logs while keeping our pipeline logs clear
logging.getLogger("httpx").setLevel(logging.WARNING)
logging.getLogger("openai").setLevel(logging.WARNING)

logger = logging.getLogger("grade_mp_2")

# ─── Step 1: Load the corpus ────────────────────────────────────────────

def load_corpus(corpus_dir: Path) -> list[dict[str, Any]]:
    """Read every .txt file in the corpus directory.

    Returns a list of dicts, each with: source (filename), title (first line),
    and text (full content).

    TODO:
      - Iterate over every *.txt file in corpus_dir (use Path.glob)
      - For each file, read its text and extract the first non-empty line as title
      - Return the list of doc dicts
    """
    
    for file_path in corpus_dir.glob("*.txt"):
      file_content = file_path.read_text(encoding="utf-8")
      title, text = file_content.split("\n\n", 1)
      doc = {
          "source": file_path.name, 
          "title": title, 
          "text": text
      }
      docs.append(doc) 
    logger.info(f"Corpus loaded into documents dict {docs}")
    return docs


# ─── Step 2: Chunk each document ────────────────────────────────────────

def chunk_document_hybrid(doc: dict[str, Any]) -> list[dict[str, Any]]:
    """Split a document into smaller chunks.

    Each chunk should be a dict with: source, title, section, text.

    Approach (your choice):
      - Simple: fixed-size windows (split text into N-character chunks with overlap)
      - Smarter: split on paragraph boundaries (\\n\\n), then pack paragraphs
        into chunks up to TARGET_CHUNK_SIZE characters

    The reference solution uses the smarter approach, plus heuristic
    section-header detection (short lines without terminal punctuation).
    Either approach is acceptable.

    TODO:
      - Pick an approach
      - Implement it
      - Return list of chunk dicts
    """
    chunker = HybridChunker(tokenizer=tokenizer, merge_peers=True)

    # Build a DoclingDocument from text value retrieved from the jsonl file....
    source = DocumentStream(name=f"{doc['source']}.md", stream=BytesIO(doc["text"].encode("utf-8")))
    dl_doc = DocumentConverter().convert(source).document
    print(f"DL DOC : {dl_doc}")
    chunks = []
    for i, chunk in enumerate(chunker.chunk(dl_doc=dl_doc), start=1):
        chunk_text = chunker.contextualize(chunk=chunk)  # recommended: includes contextual headings
        print(f"Contextuatlized Chunk text :::: {chunk_text}")
        # alternatively: chunk_text = chunk.text
        chunks.append({
            "source": doc["source"],
            "title": doc["title"],
            "section": i,          # or derive from chunk metadata
            "text": chunk_text,    # must be a string
        })
    return chunks

def chunk_document(doc: dict[str, Any]) -> list[dict[str, Any]]:
    """Split a document into smaller chunks.

    Each chunk should be a dict with: source, title, section, text.

    Approach (your choice):
      - Simple: fixed-size windows (split text into N-character chunks with overlap)
      - Smarter: split on paragraph boundaries (\\n\\n), then pack paragraphs
        into chunks up to TARGET_CHUNK_SIZE characters

    The reference solution uses the smarter approach, plus heuristic
    section-header detection (short lines without terminal punctuation).
    Either approach is acceptable.

    TODO:
      - Pick an approach
      - Implement it
      - Return list of chunk dicts
    """
    chunks = []
    source = doc["source"]
    title = doc["title"]
    text = doc["text"]    
    
    start = 0
    section = 1
    while start < len(text):
        end = start + TARGET_CHUNK_SIZE
        chunk_text = text[start:end]
        chunks.append({
            "source": source,
            "title": title,
            "section": section,
            "text": chunk_text
        })
        section += 1
        start += TARGET_CHUNK_SIZE - CHUNK_OVERLAP

    return chunks


# Generate chunks

# ─── Step 3: Embed text ─────────────────────────────────────────────────

def embed_texts(texts: list[str], model: str = EMBEDDING_MODEL, batch_size: int = 100) -> list[list[float]]:
    """Generate OpenAI embeddings in batches while preserving order."""
    vectors: list[list[float]] = []
    for i in range(0, len(texts), batch_size):
        batch = texts[i : i + batch_size]
        response = openai.embeddings.create(model=model, input=batch)
        total_tokens = response.usage.total_tokens if response.usage else 0
        batch_vecs = [item.embedding for item in sorted(response.data, key=lambda x: x.index)]
        vectors.extend(batch_vecs)
    #logger.info(vectors)
    return vectors


# ─── Step 4: Set up the Qdrant collection ───────────────────────────────

def setup_collection(client: QdrantClient, vector_size: int) -> None:
    """Create (or recreate) the Qdrant collection.

    TODO:
      - Use client.create_collection / delete+create as needed
      - VectorParams with EMBEDDING_DIM and Distance.COSINE
    """
    if client.collection_exists(COLLECTION_NAME):
        logger.info(f"  -> Deleting existing Qdrant collection '{COLLECTION_NAME}'...")
        client.delete_collection(collection_name=COLLECTION_NAME)
        time.sleep(1)

    logger.info(f"  -> Creating Qdrant collection '{COLLECTION_NAME}' (size={vector_size}, cosine)...")
    client.create_collection(
        collection_name=COLLECTION_NAME,
        vectors_config=VectorParams(size=vector_size, distance=Distance.COSINE),
    )

# ─── Step 5: Ingest chunks into Qdrant ──────────────────────────────────

def ingest_chunks(chunks: list[dict[str, Any]]) -> None:
    """Embed every chunk and upsert into Qdrant.

    TODO:
      - Call embed_texts on the chunk texts
      - Build PointStruct objects (id=uuid, vector, payload=chunk dict)
      - qdrant.upsert
    """
    setup_collection(qdrant, EMBEDDING_DIM)
    
    embedding_data = embed_texts([chunk["text"] for chunk in chunks])
    points: list[PointStruct] = []

    for chunk, vector in zip(chunks, embedding_data):
        point_id = str(uuid.uuid5(uuid.NAMESPACE_DNS, f"{chunk['source']}_{chunk['section']}_{chunk['text'][:40]}"))
        payload = {
            "source": chunk["source"],
            "title": chunk["title"],
            "section": chunk["section"],
            "text": chunk["text"],
        }
        points.append(PointStruct(id=point_id, vector=vector, payload=payload))

    qdrant.upsert(collection_name=COLLECTION_NAME, points=points)


# ─── Step 6: Retrieve ───────────────────────────────────────────────────

def retrieve(query: str, k: int = 3) -> list[dict[str, Any]]:
    """Retrieve top-k chunks for a query.

    TODO:
      - Embed the query
      - qdrant.query_points with the query vector, limit=k
      - Return list of chunk dicts (include score for citations)
    """
    embed_quest = openai.embeddings.create(model=EMBEDDING_MODEL, input=query)
    response = qdrant.query_points(
        collection_name=COLLECTION_NAME,
        query=embed_quest.data[0].embedding,
        limit=k,
        with_payload=True,
    )

    results = []
    for point in response.points:
        payload = point.payload or {}
        results.append(
            {
                "score": point.score,
                "source": payload.get("source"),
                "title": payload.get("title"),
                "section": payload.get("section"),
                "text": payload.get("text"),
            }
        )
    print(f"User Query :::::: {query}")
    print(f"Results score :::::: {point.score}")
    print(f"Answer ::::: {payload.get('text')}")
    return results


# ─── Step 7: Generate the answer ────────────────────────────────────────

SYSTEM_PROMPT = """You are a helpful assistant answering questions about a small
collection of Sherlock Holmes stories. You will be given the user's question and
several relevant excerpts. Use ONLY the provided excerpts to answer. If the
excerpts don't contain the answer, say so plainly. Cite the source (story title
+ section) in your answer."""


def answer(question: str, k: int = 3) -> dict[str, Any]:
    """End-to-end: retrieve, format context, call LLM, return result."""
    start = time.time()
    hits = retrieve(question, k=k)

    context_blocks = []
    citations = []
    for hit in hits:
        title = hit.get("title")
        source = hit.get("source")
        section = hit.get("section")
        text = hit.get("text")
        context_blocks.append(f"[Source: {source}]\n{text}")
        citations.append({"source": hit.get("source"), "title": title, "section": section, "score": hit.get("score"), "text": hit.get("text")})
        print(f"Title: {title} - Section: {section}")
    #print(f"Citations:: {citations}")
    #print(f"Context Blocks ::::: {context_blocks}")
    context_str = "\n\n---\n\n".join(context_blocks) if context_blocks else "(no relevant excerpts found)"
    #print(f"Context String ::::: {context_str}")

    response = openai.chat.completions.create(
        model=CHAT_MODEL,
        temperature=0.0,
        messages=[
            {"role": "system", "content": SYSTEM_PROMPT},
            {
                "role": "user",
                "content": f"Question: {question}\n\nRetrieved excerpts:\n{context_str}",
            },
        ],
    )

    return {
        "question": question,
        "answer": response.choices[0].message.content,
        "citations": citations,
        "latency_ms": int((time.time() - start) * 1000),
    }

# ─── Validation harness (provided — do not modify) ──────────────────────

def validate_against(jsonl_path: Path) -> None:
    questions = [json.loads(line) for line in jsonl_path.read_text().splitlines() if line.strip()]
    logger.info(f"\n  Validating {len(questions)} questions from {jsonl_path.name}…\n")

    hits = 0
    for q in questions:
        result = answer(q["question"], k=3)
        cited_sources = {cit["source"] for cit in result["citations"]}
        source_hit = q["expected_source"] in cited_sources

        ans_lower = result["answer"].lower()
        print(f"Answer ::: {ans_lower}")
        #print(f"Facts ::: {fact.lower()}")
        facts_hit = sum(1 for fact in q.get("expected_facts", []) if fact.lower() in ans_lower)
        facts_total = len(q.get("expected_facts", []))

        verdict = "✓" if source_hit else "✗"
        logger.info(f"  {verdict} {q['id']}")
        logger.info(f"      Q: {q['question']}")
        logger.info(f"      Cited: {', '.join(cited_sources)}")
        logger.info(f"      Expected: {q['expected_source']}")
        logger.info(f"      Facts matched: {facts_hit}/{facts_total}")
        logger.info(f"      Latency: {result.get('latency_ms', '?')}ms")
        if source_hit:
            hits += 1

    logger.info(f"  Source-match: {hits}/{len(questions)}")


# ─── CLI (provided — do not modify) ─────────────────────────────────────

def cmd_ingest() -> None:
    logger.info("→ Loading corpus…")
    docs = load_corpus(CORPUS_DIR)
    logger.info(f"  {len(docs)} documents loaded")

    logger.info("→ Chunking…")
    all_chunks: list[dict[str, Any]] = []
    for doc in docs:
        chunks = chunk_document_hybrid(doc)
        all_chunks.extend(chunks)
        logger.info(f"  {doc['source']}: {len(chunks)} chunks")

    logger.info(f"→ Total chunks: {len(all_chunks)}")
    logger.info("→ Ingesting (creates collection + upserts)…")
    ingest_chunks(all_chunks)
    logger.info("\n✓ Done. Try: python mp2_rag.py ask")


def cmd_ask() -> None:
    logger.info("Mini-RAG over the Sherlock Holmes corpus.")
    logger.info("Type your question. Empty line or Ctrl-C to exit.\n")
    while True:
        try:
            q = input("? ").strip()
        except (EOFError, KeyboardInterrupt):
            logger.info()
            return
        if not q:
            return
        result = answer(q, k=3)
        logger.info(f"\n{result['answer']}\n")
        logger.info("  Sources:")
        for c in result["citations"]:
            logger.info(f"    - {c['title']} — {c['section']} - {c['score']}")
        logger.info(f"  Latency: {result.get('latency_ms', '?')}ms\n")


def cmd_validate() -> None:
    validate_against(DATA_DIR / "predefined_questions.jsonl")
    learner_path = DATA_DIR / "learner_questions.jsonl"
    if learner_path.exists():
        first = json.loads(learner_path.read_text().splitlines()[0])
        if not first["question"].startswith("Replace this"):
            validate_against(learner_path)


def main() -> None:
    if len(sys.argv) < 2:
        logger.info(__doc__)
        sys.exit(0)
    cmd = sys.argv[1]
    if cmd == "ingest":   cmd_ingest()
    elif cmd == "ask":    cmd_ask()
    elif cmd == "validate": cmd_validate()
    else:
        logger.info(f"Unknown command: {cmd}\n")
        logger.info(__doc__)
        sys.exit(1)


if __name__ == "__main__":
    main()
