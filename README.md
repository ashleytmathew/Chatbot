# Azure RAG Chatbot

A Retrieval-Augmented Generation (RAG) chatbot built on Azure AI Search and Azure OpenAI. Documents are automatically ingested, chunked, and embedded into a vector search index. A conversational interface queries the index using hybrid search and generates grounded responses via GPT-4o.

---

## Architecture

```
Azure Blob Storage
       │
       ▼
Azure AI Search Indexer
       │
       ▼
Skillset Pipeline
  ├── DocumentExtractionSkill   (extracts text from PDFs and documents)
  ├── SplitSkill                (chunks text, 300 chars with 50 char overlap)
  └── AzureOpenAIEmbeddingSkill (generates 1536-dim vectors per chunk)
       │
       ▼
AI Search Index  (hybrid: keyword + vector via RRF scoring)
       │
       ▼
Query Pipeline
  ├── Query rewrite             (GPT-4o rewrites user prompt for better search)
  ├── Hybrid search             (keyword + vector search combined)
  └── GPT-4o response           (grounded answer from retrieved chunks)
```

---

## Tech Stack

| Service | Purpose |
|---|---|
| Azure AI Search | Vector + keyword search index, indexer, skillset |
| Azure OpenAI (GPT-4o) | Query rewriting, response generation |
| Azure OpenAI (text-embedding-3-small) | Generating 1536-dim vector embeddings |
| Azure Blob Storage | Document source for the indexer pipeline |
| Azure AI Document Intelligence | PDF and document extraction (upcoming) |
| Python | Orchestration and query pipeline |

---

## Project Structure

```
├── connection.py          # Centralised Azure + OpenAI client setup
├── create_index.py        # Creates AI Search index with vector field
├── create_skillset.py     # Defines 3-skill enrichment pipeline
├── create_indexer.py      # Creates blob data source and indexer
├── main.py                # Entry point — conversational query loop
├── query.py               # Hybrid search + query rewrite + GPT response
├── chat_session.py        # Conversation history management
├── ingest.py              # Manual document ingestion (JSON)
├── ingest_chunks.py       # Manual chunking pipeline (experimental)
├── chunker.py             # Chunking strategies: fixed, overlap, sentence, token
├── reset_indexer.py       # Resets and reruns the indexer
├── test_index.py          # Verifies documents in the search index
├── test_status_indexer.py # Checks indexer run status and warnings
├── test_aoai.py           # Tests Azure OpenAI embedding connection
├── data/                  # Sample documents (pet care guides)
├── .env.example           # Environment variable template
└── .gitignore
```

---

## Setup

### Prerequisites

- Azure subscription
- Azure AI Search service (Basic tier or above recommended)
- Azure OpenAI resource with:
  - `gpt-4o` deployment
  - `text-embedding-3-small` deployment
- Azure Blob Storage account
- Python 3.10+

### Install dependencies

```bash
python -m venv .venv
source .venv/bin/activate       # Windows: .venv\Scripts\activate
pip install azure-search-documents azure-ai-formrecognizer openai python-dotenv tiktoken
```

### Configure environment

Copy `.env.example` to `.env` and fill in your values:

```bash
cp .env.example .env
```

### Deploy the pipeline (run in order)

```bash
python create_index.py        # Create the search index
python create_skillset.py     # Create the skillset
python create_indexer.py      # Create indexer + trigger first run
```

Upload documents to your blob container — the indexer will process them automatically.

### Run the chatbot

```bash
python main.py
```

---

## How RAG Works

Traditional LLMs answer from training data, which can be stale or hallucinated. RAG grounds the model in your own documents:

1. **Retrieval** — the user's question is converted to a vector and matched against document chunks in the search index
2. **Augmentation** — the most relevant chunks are injected into the prompt as context
3. **Generation** — GPT-4o answers using only the provided context, not its training data

This project uses **hybrid search** (keyword + vector combined via Reciprocal Rank Fusion), which outperforms either approach alone. RRF scores typically range from `0.01` to `0.1`.

---

## Key Concepts Demonstrated

- Azure AI Search index design (vector fields, filterable fields, key field with keyword analyzer)
- Skillset pipelines with index projections (one index document per chunk)
- `DocumentExtractionSkill` for PDF ingestion via `allowSkillsetToReadFileData`
- Hybrid search with `VectorizedQuery`
- Conversation memory via chat history
- Query rewriting for better retrieval accuracy
- Document security fields (`visibility`, `team_id`, `user_id`) ready for filtering

---

## Roadmap

- [ ] Upgrade to `AzureAIDocumentIntelligenceSkill` for layout-aware PDF extraction
- [ ] Add document security filtering per user/team
- [ ] Convert to AI agent architecture (Phase 3)
- [ ] Production deployment patterns (Phase 4)
