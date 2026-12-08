# Architecture

## Full System Diagram

```
┌──────────────────────────────────────────────────────────────────────┐
│                        Browser / Client                              │
│                       Frontend  :3000                                │
│              (nginx — HTML, CSS, JS, React-free SPA)                 │
└──────────────────────────────┬───────────────────────────────────────┘
                               │  HTTPS / REST
                               ▼
┌──────────────────────────────────────────────────────────────────────┐
│                  Python FastAPI Service  :8000                       │
│                                                                      │
│  ┌─────────────────┐  ┌──────────────────┐  ┌────────────────────┐  │
│  │ query_normalizer│  │intent_classifier │  │ sector_classifier  │  │
│  └────────┬────────┘  └────────┬─────────┘  └────────┬───────────┘  │
│           └───────────────────┬┘                     │              │
│                               ▼                      │              │
│  ┌────────────────────────────────────────────────────┐             │
│  │             llm_service  /  rag_service             │             │
│  └────────────────────────────────────────────────────┘             │
│                               │  POST /internal/query               │
│                               ▼                                     │
└──────────────────────────────────────────────────────────────────────┘
                               │
                               ▼
┌──────────────────────────────────────────────────────────────────────┐
│                   Go Orchestrator  :8080                             │
│                                                                      │
│   ┌────────────────┐    ┌──────────────────┐    ┌───────────────┐   │
│   │  Domain Router │    │  Common Crawl    │    │  Rust Client  │   │
│   │  (sector map)  │    │  CDXJ Client     │    │  (HTTP/JSON)  │   │
│   └───────┬────────┘    └────────┬─────────┘    └──────┬────────┘   │
│           │                     │                      │            │
│           │ SQL query           │ CDXJ index fetch     │ POST       │
└───────────┼─────────────────────┼──────────────────────┼────────────┘
            │                     │                      │
            ▼                     ▼                      ▼
┌───────────────────┐   ┌─────────────────────┐  ┌─────────────────────┐
│  PostgreSQL :5432 │   │  Common Crawl CDX   │  │  Rust Engine :9000  │
│  (pgvector)       │   │  index.commoncrawl  │  │                     │
│                   │   │  .org               │  │  Parquet reader     │
│  sectors          │   │                     │  │  Domain discovery   │
│  categories       │   │  CDXJ responses →   │  │  Sector processor   │
│  domain_registry  │   │  URL + mime + status│  │  URL extractor      │
│  domain_urls      │   └─────────────────────┘  └─────────────────────┘
│  search_history   │
│  search_results   │
│  snapshots        │
└───────────────────┘
```

---

## Component Descriptions

### Frontend (nginx, port 3000)
A single-page application served by nginx. Provides:
- Search bar with sector selector (Technology / Health / Both / Auto Detect)
- Three-column results layout: filters, result cards, search summary
- Analytics, Snapshots, and Settings pages
- JavaScript fetch calls to the Python service at `/api/v1/*`

### Python FastAPI Service (port 8000)
Entry point for all user queries.

Modules:
| Module | Responsibility |
|--------|----------------|
| `query_normalizer` | Strip punctuation noise, normalise whitespace |
| `intent_classifier` | Classify intent as informational / navigational / transactional |
| `sector_classifier` | Map query to Technology, Medical, Both, or Auto |
| `llm_service` | LLM calls (local BGE extractive or OpenAI generative) |
| `rag_service` | Retrieve–Augment–Generate pipeline |
| `result_processor` | Merge and deduplicate Go results |
| `relevance_scorer` | Cosine similarity re-ranking |

### Go Orchestrator (port 8080)
Central coordination layer.

- Receives classified queries from Python.
- Queries PostgreSQL for registered domains matching the sector.
- Calls Rust for Parquet-based discovery of additional domain candidates.
- Concurrently queries the Common Crawl CDXJ index for each domain.
- Parses CDXJ (newline-delimited JSON) responses.
- Aggregates, deduplicates, and returns results to Python.

### Rust Engine (port 9000)
High-performance data processing, written with `actix-web`.

Modules:
| Module | Responsibility |
|--------|----------------|
| `parquet_reader` | Read domain/sector Parquet files |
| `domain_discovery` | Keyword-based domain matching |
| `sector_processor` | Map domain records to sector codes |
| `result_serializer` | Serialise results to JSON for Go |

### PostgreSQL with pgvector (port 5432)
Single source of truth for all persistent data. Extensions: `vector` (pgvector), `pgcrypto`.

---

## Data Flow — Search Request

```
1.  User types query in frontend → POST /api/v1/search  →  Python

2.  Python:
    a. Normalise query (strip noise, lowercase)
    b. Classify intent (LLM or heuristic)
    c. Classify sector (embedding similarity)

3.  Python → POST /internal/query → Go

4.  Go (concurrent):
    a. Query domain_registry in PostgreSQL for sector domains
    b. POST /internal/domain-discovery → Rust (Parquet candidates)
    c. For each domain: GET CDXJ index at index.commoncrawl.org

5.  Rust:
    a. Read Parquet file(s)
    b. Filter rows by keyword/sector
    c. Return domain list with URLs and scores

6.  Common Crawl (external):
    a. Return CDXJ lines for each domain
    b. Go parses: url, status, mime, timestamp

7.  Go aggregates results → response JSON → Python

8.  Python:
    a. Re-rank with embedding similarity (BGE)
    b. LLM summarisation
    c. Persist to search_history + search_results
    d. Return structured SearchResponse to frontend

9.  Frontend renders result cards, summary panel, scores
```

---

## Database Schema Summary

| Table            | Purpose |
|------------------|---------|
| `sectors`        | Technology / Medical sector definitions |
| `categories`     | Sub-categories per sector (e.g. AI, Oncology) |
| `domain_registry`| Registered and verified domains with trust scores |
| `domain_urls`    | Individual URLs per domain (crawl metadata) |
| `search_history` | Record of every search (query, sector, timing) |
| `search_results` | Individual result records linked to a search |
| `snapshots`      | Named JSONB snapshots of full search result sets |

Vectors are stored as `vector(384)` (BGE-small-en-v1.5 dimension) on `search_results` for similarity search.

---

## Inter-Service Communication

| Caller  | Callee            | Protocol  | Path                          |
|---------|-------------------|-----------|-------------------------------|
| Frontend | Python           | HTTP REST | `POST /api/v1/search`         |
| Python  | Go               | HTTP REST | `POST /internal/query`        |
| Python  | PostgreSQL       | TCP/asyncpg | —                           |
| Go      | PostgreSQL       | TCP/pgx   | —                             |
| Go      | Rust             | HTTP REST | `POST /internal/domain-discovery` |
| Go      | Common Crawl CDX | HTTPS     | `GET https://index.commoncrawl.org/{id}-index/` |

All internal HTTP calls use configurable timeouts and retry logic. No message broker is involved; all communication is synchronous request/response.

---

## Technology Choices

| Technology | Rationale |
|------------|-----------|
| **Python / FastAPI** | Async, Pydantic validation, easy ML library integration (sentence-transformers, OpenAI SDK) |
| **Go** | Native concurrency for fan-out Common Crawl requests; low memory per goroutine |
| **Rust / actix-web** | Zero-cost abstractions for Parquet processing of large datasets; predictable latency |
| **PostgreSQL + pgvector** | Relational integrity plus ANN vector search in one engine — avoids a separate vector DB |
| **Common Crawl** | Open, regularly updated web index covering billions of URLs; no crawling infrastructure needed |
| **nginx** | Minimal static file server; doubles as reverse proxy in production |
| **Docker Compose** | Single-command local bring-up; mirrors production topology |
