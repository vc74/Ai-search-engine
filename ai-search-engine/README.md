 # AI-Powered Technology & Medical Search Engine

A fully connected, production-oriented search engine for Technology and Medical domains, built with Python (FastAPI), Go, Rust, PostgreSQL/pgvector, and Common Crawl integration.

---

## Architecture Overview

```
┌─────────────────────────────────────────────────────────────┐
│                     Frontend  :3000                         │
│            (HTML / CSS / JS served by nginx)                │
└───────────────────────────┬─────────────────────────────────┘
                            │  HTTP
┌───────────────────────────▼─────────────────────────────────┐
│               Python FastAPI Service  :8000                 │
│  • Query normalisation & LLM intent understanding           │
│  • Sector/category classification                           │
│  • Result ranking, relevance scoring, LLM summarisation     │
│  • RAG integration                                          │
└───────────┬───────────────────────────────┬─────────────────┘
            │  POST /internal/query         │  asyncpg
            ▼                               ▼
┌───────────────────────┐       ┌───────────────────────────┐
│  Go Orchestrator :8080│       │   PostgreSQL  :5432       │
│  • Domain routing     │◄─────►│   (pgvector)              │
│  • Concurrent CC fetch│       │   sectors / categories    │
│  • CDXJ index parsing │       │   domain_registry         │
│  • Response assembly  │       │   search_history          │
└───────────┬───────────┘       └───────────────────────────┘
            │  POST /internal/domain-discovery
            ▼
┌───────────────────────────────────────────────────────────┐
│                   Rust Engine  :9000                      │
│  • Parquet file reading (domain/sector/category data)     │
│  • High-performance domain discovery & URL extraction     │
│  • Sector and category metadata processing                │
└───────────────────────────────────────────────────────────┘
```

---

## Service URLs

| Service          | Port | Local URL                          |
|------------------|------|------------------------------------|
| Frontend         | 3000 | http://localhost:3000              |
| Python FastAPI   | 8000 | http://localhost:8000/docs         |
| Go Orchestrator  | 8080 | http://localhost:8080/internal/health |
| Rust Engine      | 9000 | http://localhost:9000/internal/health |
| PostgreSQL       | 5432 | localhost:5432                     |

---

## Prerequisites

### Docker (recommended)
- [Docker Desktop](https://www.docker.com/products/docker-desktop/) 24+
- Docker Compose v2 (bundled with Docker Desktop)

### Manual setup
- Python 3.11+
- Go 1.22+
- Rust 1.75+ (`rustup` recommended)
- PostgreSQL 15+ with the [pgvector](https://github.com/pgvector/pgvector) extension

---

## Quick Start with Docker

```bash
cd ai-search-engine

# Copy and optionally edit environment variables
cp .env.example .env

# Build images and start all services
docker-compose up --build

# Open the frontend
# http://localhost:3000
```

All five services (postgres, rust-engine, go-service, python-service, frontend) start in dependency order. PostgreSQL is seeded automatically from `database/schema.sql` and `database/seed.sql` on first run.

---

## Manual Setup

### 1. PostgreSQL

```bash
# Start a pgvector-enabled Postgres instance
docker run -d \
  --name ai_postgres \
  -e POSTGRES_PASSWORD=postgres \
  -e POSTGRES_DB=ai_search_engine \
  -p 5432:5432 \
  pgvector/pgvector:pg16

# Apply schema and seed data
psql -U postgres -d ai_search_engine -f database/schema.sql
psql -U postgres -d ai_search_engine -f database/seed.sql
```

### 2. Rust Engine

```bash
cd ai-search-engine/rust-engine
cargo build --release
RUST_PORT=9000 RUST_LOG=info ./target/release/rust-engine
```

### 3. Go Orchestrator

```bash
cd ai-search-engine/go-service
go mod tidy
DATABASE_URL=postgresql://postgres:postgres@localhost:5432/ai_search_engine \
  RUST_URL=http://localhost:9000 \
  CC_CRAWL_ID=CC-MAIN-2025-18 \
  go run ./cmd
```

### 4. Python Service

```bash
cd python-query-service-corrected
python -m venv .venv
source .venv/bin/activate        # Windows: .venv\Scripts\activate
pip install -r requirements.txt
cp .env.example .env              # edit DATABASE_URL, GO_URL, etc.
uvicorn app.main:app --reload --port 8000
```

### 5. Frontend

```bash
# Option A — open directly (dev mode, no server required)
open ai-search-engine/frontend/index.html

# Option B — nginx (matches Docker setup)
cd ai-search-engine/frontend
nginx -c nginx.conf

# Option C — Python dev server
python -m http.server 3000
```

---

## Environment Variables

| Variable            | Default                                                | Service        | Description                                |
|---------------------|--------------------------------------------------------|----------------|--------------------------------------------|
| `POSTGRES_DB`       | `ai_search_engine`                                     | postgres       | Database name                              |
| `POSTGRES_USER`     | `postgres`                                             | postgres       | Database user                              |
| `POSTGRES_PASSWORD` | `postgres`                                             | postgres       | Database password                          |
| `POSTGRES_HOST`     | `localhost`                                            | postgres       | Host (manual setup)                        |
| `POSTGRES_PORT`     | `5432`                                                 | postgres       | Port                                       |
| `DATABASE_URL`      | `postgresql://postgres:postgres@localhost:5432/ai_search_engine` | python | Full connection string |
| `GO_URL`            | `http://localhost:8080`                                | python         | Go orchestrator base URL                   |
| `EMBEDDING_MODEL`   | `BAAI/bge-small-en-v1.5`                               | python         | Sentence-transformer model for embeddings  |
| `CLASSIFY_THRESHOLD`| `0.45`                                                 | python         | Minimum confidence for sector classification |
| `CACHE_TTL_SECONDS` | `1800`                                                 | python         | Result cache TTL                           |
| `CC_CRAWL_ID`       | `CC-MAIN-2025-18`                                      | python / go    | Common Crawl index ID                      |
| `CANDIDATE_LIMIT`   | `10`                                                   | python         | Max domain candidates per query            |
| `LLM_PROVIDER`      | `local`                                                | python         | `local`, `openai`, or `auto`               |
| `OPENAI_API_KEY`    | _(empty)_                                              | python         | OpenAI key (optional)                      |
| `OPENAI_MODEL`      | `gpt-4o-mini`                                          | python         | OpenAI model name                          |
| `PORT`              | `8080`                                                 | go             | Go service listen port                     |
| `DB_URL`            | same as `DATABASE_URL`                                 | go             | Postgres connection string for Go          |
| `RUST_URL`          | `http://localhost:9000`                                | go             | Rust engine base URL                       |
| `REQUEST_TIMEOUT_SEC`| `30`                                                  | go             | Outbound HTTP timeout                      |
| `HOST`              | `0.0.0.0`                                              | rust           | Bind address                               |
| `RUST_PORT`         | `9000`                                                 | rust           | Rust engine listen port                    |
| `RUST_LOG`          | `info`                                                 | rust           | Log level                                  |

---

## API Endpoints

### Python Service (port 8000)

| Method | Path                          | Description                        |
|--------|-------------------------------|------------------------------------|
| POST   | `/api/v1/search`              | Main search — classify, route, rank, summarise |
| GET    | `/api/v1/search/{id}`         | Retrieve a previous search by ID   |
| GET    | `/api/v1/search/history`      | Recent search history              |
| GET    | `/api/v1/analytics`           | Live analytics (counts, top domains, avg time) |
| GET    | `/api/v1/snapshots`           | List saved snapshots               |
| POST   | `/api/v1/snapshots`           | Save a snapshot of a search result |
| POST   | `/api/v1/query/analyze`       | Standalone query analysis (intent + sector) |
| POST   | `/api/v1/discovery/candidates`| Domain candidate discovery         |
| GET    | `/health`                     | Python service health check        |

### Go Service (port 8080)

| Method | Path                            | Description                              |
|--------|---------------------------------|------------------------------------------|
| POST   | `/internal/query`               | Execute orchestrated search              |
| POST   | `/api/v1/search`                | Public search alias                      |
| GET    | `/internal/domains`             | List registered domains from PostgreSQL  |
| POST   | `/internal/common-crawl/search` | Direct Common Crawl CDXJ index query     |
| GET    | `/health`                       | Go health check                          |
| GET    | `/internal/health`              | Go internal health check                 |

### Rust Engine (port 9000)

| Method | Path                       | Description                        |
|--------|----------------------------|------------------------------------|
| POST   | `/internal/domain-discovery` | Parquet-based domain discovery   |
| GET    | `/internal/health`         | Rust health check                  |

---

## Search Request Example

```bash
curl -X POST http://localhost:8000/api/v1/search \
  -H "Content-Type: application/json" \
  -d '{"query": "latest developments in artificial intelligence", "sector": "technology"}'
```

**Response:**
```json
{
  "search_id": "uuid",
  "summary": {
    "query": "latest developments in artificial intelligence",
    "normalized_query": "latest developments artificial intelligence",
    "intent": "informational",
    "top_sector": "technology",
    "sectors_searched": ["technology"],
    "total_results": 18,
    "processing_time_ms": 1240,
    "summary_text": "Found 18 results covering AI research..."
  },
  "results": [
    {
      "title": "...",
      "url": "https://arxiv.org/...",
      "domain": "arxiv.org",
      "sector": "technology",
      "similarity_score": 0.87,
      "relevance_score": 0.91,
      "trust_score": 0.97,
      "verification_status": "verified",
      "source_type": "common_crawl"
    }
  ]
}
```

---

## LLM Configuration

The service runs without an API key, using the BGE embedding model for extractive summaries.

To enable OpenAI:
```env
LLM_PROVIDER=openai
OPENAI_API_KEY=sk-...
OPENAI_MODEL=gpt-4o-mini
```

---

## Project Structure

```
ai-search-engine/                 ← this directory
├── database/
│   ├── schema.sql                ← full DDL (pgvector, all tables)
│   ├── seed.sql                  ← initial domains and categories
│   ├── migrations/
│   └── ERD.md
├── frontend/
│   ├── index.html
│   ├── nginx.conf
│   ├── pages/
│   │   ├── analytics.html
│   │   ├── snapshots.html
│   │   └── settings.html
│   ├── services/
│   │   └── api.js
│   └── styles/
│       └── main.css
├── go-service/
│   ├── cmd/main.go
│   ├── config/config.go
│   ├── internal/
│   │   ├── commoncrawl/client.go
│   │   ├── db/postgres.go
│   │   ├── handler/
│   │   ├── orchestrator/
│   │   └── rust/client.go
│   ├── Dockerfile
│   ├── go.mod
│   └── go.sum
├── rust-engine/
│   ├── src/
│   │   ├── main.rs
│   │   ├── domain_discovery.rs
│   │   ├── handler.rs
│   │   ├── parquet_reader.rs
│   │   ├── result_serializer.rs
│   │   └── sector_processor.rs
│   ├── Dockerfile
│   └── Cargo.toml
├── docs/
│   ├── architecture.md
│   ├── api.md
│   └── setup.md
├── docker-compose.yml
├── nginx.conf
└── .env.example

python-query-service-corrected/   ← Python FastAPI service (sibling)
├── app/
│   ├── api/routes/
│   ├── core/
│   ├── data/
│   ├── db/
│   ├── schemas/
│   └── services/
├── Dockerfile
└── requirements.txt
```

---

## Development Notes

- The Common Crawl crawl ID (`CC_CRAWL_ID`) must match a live index listed at https://index.commoncrawl.org/collinfo.json. Update it as new crawls are published.
- PostgreSQL is the single source of truth for domain registration. Rust reads Parquet representations of the same data for high-throughput filtering; it does not maintain a separate registry.
- The Python service works without an `OPENAI_API_KEY`. Set `LLM_PROVIDER=local` (the default) to use the BGE model for both embedding and extractive summarisation.
- On first Docker run, postgres initialises the schema and seed data automatically. If you rebuild the volume, the data is re-seeded.
- The Go service logs at `INFO` level to stdout. Set `GIN_MODE=release` or use structured logging redirection in production.
