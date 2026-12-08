# Setup Guide

This guide covers every component for a full manual (non-Docker) setup. For Docker Compose, see the [README](../README.md).

---

## 1. PostgreSQL with pgvector

### Install pgvector

The simplest approach is Docker:

```bash
docker run -d \
  --name ai_postgres \
  -e POSTGRES_USER=postgres \
  -e POSTGRES_PASSWORD=postgres \
  -e POSTGRES_DB=ai_search_engine \
  -p 5432:5432 \
  pgvector/pgvector:pg16
```

For a local PostgreSQL 15/16 install, build pgvector from source:

```bash
# macOS (Homebrew)
brew install pgvector

# Debian/Ubuntu
sudo apt-get install -y postgresql-16-pgvector

# From source (any platform with PostgreSQL dev headers)
git clone https://github.com/pgvector/pgvector.git
cd pgvector
make && sudo make install
```

Then enable the extension in your database:

```sql
CREATE EXTENSION IF NOT EXISTS vector;
CREATE EXTENSION IF NOT EXISTS pgcrypto;
```

### Apply Schema and Seed Data

```bash
# Create the database (skip if using Docker — it was created automatically)
psql -U postgres -c "CREATE DATABASE ai_search_engine;"

# Apply schema
psql -U postgres -d ai_search_engine -f database/schema.sql

# Apply seed data
psql -U postgres -d ai_search_engine -f database/seed.sql
```

### Verify

```bash
psql -U postgres -d ai_search_engine -c "\dt"
# Should list: sectors, categories, domain_registry, domain_urls,
#              search_history, search_results, snapshots
```

---

## 2. Python Service

### Requirements
- Python 3.11+
- pip

### Setup

```bash
cd python-query-service-corrected

# Create virtual environment
python -m venv .venv

# Activate
source .venv/bin/activate        # Linux / macOS
.venv\Scripts\activate           # Windows PowerShell

# Install dependencies
pip install -r requirements.txt
```

### Environment Variables

Copy the example file and edit:

```bash
cp ../ai-search-engine/.env.example .env
```

Minimum required values:

```env
DATABASE_URL=postgresql://postgres:postgres@localhost:5432/ai_search_engine
GO_URL=http://localhost:8080
EMBEDDING_MODEL=BAAI/bge-small-en-v1.5
LLM_PROVIDER=local
CC_CRAWL_ID=CC-MAIN-2025-18
```

### Run

```bash
uvicorn app.main:app --reload --port 8000
```

The service will download the BGE embedding model on first start (approximately 130 MB). It is cached in `~/.cache/huggingface/`.

### Verify

```bash
curl http://localhost:8000/health
```

---

## 3. Go Orchestrator

### Requirements
- Go 1.22+

```bash
# Check version
go version
```

### Setup

```bash
cd ai-search-engine/go-service

# Download dependencies
go mod tidy
```

### Environment Variables

```env
PORT=8080
DATABASE_URL=postgresql://postgres:postgres@localhost:5432/ai_search_engine
RUST_URL=http://localhost:9000
CC_CRAWL_ID=CC-MAIN-2025-18
REQUEST_TIMEOUT_SEC=30
```

### Run

```bash
DATABASE_URL=postgresql://postgres:postgres@localhost:5432/ai_search_engine \
  RUST_URL=http://localhost:9000 \
  CC_CRAWL_ID=CC-MAIN-2025-18 \
  go run ./cmd
```

Or build first:

```bash
go build -o go-service ./cmd
./go-service
```

### Verify

```bash
curl http://localhost:8080/internal/health
```

---

## 4. Rust Engine

### Requirements
- Rust 1.75+ and Cargo (install via [rustup](https://rustup.rs))

```bash
# Install rustup
curl --proto '=https' --tlsv1.2 -sSf https://sh.rustup.rs | sh
source "$HOME/.cargo/env"

# Check version
rustc --version
```

### Build and Run

```bash
cd ai-search-engine/rust-engine

# Development build
cargo run

# Production build (recommended)
cargo build --release
RUST_PORT=9000 RUST_LOG=info ./target/release/rust-engine
```

### Verify

```bash
curl http://localhost:9000/internal/health
```

---

## 5. Frontend

### Development (no server required)

Open `ai-search-engine/frontend/index.html` directly in a browser.

The frontend uses relative paths, so it works from the filesystem for development. API calls target `http://localhost:8000` by default (configured in `frontend/services/api.js`).

### Serve with nginx

```bash
cd ai-search-engine
nginx -c frontend/nginx.conf
# Serves at http://localhost:80
```

### Serve with Python (quick)

```bash
cd ai-search-engine/frontend
python -m http.server 3000
# Open http://localhost:3000
```

---

## 6. Environment Variable Configuration Reference

See [../.env.example](../.env.example) for all variables. For each service:

**Python** reads: `DATABASE_URL`, `GO_URL`, `EMBEDDING_MODEL`, `CLASSIFY_THRESHOLD`, `CACHE_TTL_SECONDS`, `CC_CRAWL_ID`, `CANDIDATE_LIMIT`, `LLM_PROVIDER`, `OPENAI_API_KEY`, `OPENAI_MODEL`

**Go** reads: `PORT`, `DATABASE_URL` (or `DB_URL`), `RUST_URL`, `CC_CRAWL_ID`, `REQUEST_TIMEOUT_SEC` (or `GO_TIMEOUT_SECONDS`)

**Rust** reads: `RUST_PORT` (or `PORT`), `RUST_LOG`, `HOST`

**PostgreSQL** reads: `POSTGRES_USER`, `POSTGRES_PASSWORD`, `POSTGRES_DB`

---

## 7. Troubleshooting

### `pg_isready` returns unhealthy
- Ensure the container is running: `docker ps`
- Check logs: `docker logs ai_postgres`
- Verify the database name matches `POSTGRES_DB`

### Python fails to connect to PostgreSQL
- Check `DATABASE_URL` — hostname must be `localhost` for manual setup, or the Docker service name (`postgres`) inside Docker Compose.
- Confirm pgvector extension: `psql -U postgres -d ai_search_engine -c "SELECT * FROM pg_extension WHERE extname = 'vector';"`

### Go cannot reach Rust
- Confirm Rust is running on port 9000: `curl http://localhost:9000/internal/health`
- Check `RUST_URL` environment variable

### Common Crawl returns no results
- The `CC_CRAWL_ID` may be outdated. Check the current list at https://index.commoncrawl.org/collinfo.json and update the variable.
- Rate limits apply. The Go service has built-in retry logic with backoff.

### Rust build fails on Alpine / musl
- Add `musl-dev`: `apk add --no-cache musl-dev`
- For OpenSSL-dependent crates, also add: `apk add --no-cache openssl-dev pkgconf`

### BGE model download fails
- Set `HF_HUB_OFFLINE=1` after first download to use the local cache.
- Use a mirror: `HF_ENDPOINT=https://hf-mirror.com`

### Port already in use
```bash
# Find what is using port 8000
lsof -i :8000       # Linux / macOS
netstat -ano | findstr :8000   # Windows
```
Kill the process or change the port in the relevant environment variable.
