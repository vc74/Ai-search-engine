<img width="1917" height="900" alt="Screenshot 2026-11-23 205248" src="https://github.com/user-attachments/assets/58509090-4047-47be-aadb-6966a367b94f" />
<img width="1897" height="916" alt="Screenshot 2026-12-09 132758" src="https://github.com/user-attachments/assets/d4f8d919-991c-43cf-8af0-10badf83ee83" />
# SearchAI — AI-Powered Search Engine

> An intelligent multi-service search engine powered by MCP web search, 200-sector BGE embeddings, and a modern React-inspired frontend.

---

## 📸 UI Screenshots

### 🏠 Home — Search Interface
![SearchAI Home Page](docs/screenshots/home.png)
*The main search interface with sector pills, filters, and result cards*

### 🔍 Search Results — MCP Web Search
![Search Results](docs/screenshots/results.png)
*Real web results with titles, descriptions, and clickable URLs returned via MCP*

### 🤖 AI Answer Panel — Out-of-Scope Query
![AI Answer Panel](docs/screenshots/ai-answer.png)
*When MCP returns direct answers, they appear in the green AI Answer panel*

### 📊 Analytics Dashboard
![Analytics](docs/screenshots/analytics.png)
*Live search statistics: total searches, top domains, recent queries*

### ⚙️ Settings & Service Health
![Settings](docs/screenshots/settings.png)
*Real-time health status of all Docker services*

---

> **To add screenshots:** open http://localhost:3000 in your browser, take screenshots, and save them to `docs/screenshots/` with the filenames above.

---

## 🏗️ Architecture

```
User Query
    ↓
Frontend (nginx :3000)
    ↓  POST /api/v1/search
Python FastAPI (:8000)
    │
    ├─ normalize_query()
    ├─ classify_intent()
    ├─ JsonSectorClassifier  ←── 200-sector BGE embeddings (metadata only)
    │
    └─ MCP web search (:8001)  ←── THE ONLY SEARCH PROVIDER
            ↓
    free-search-mcp (DuckDuckGo / Bing / Seznam)
            ↓
    Real URLs + descriptions
            ↓
    Persist to PostgreSQL
            ↓
    Return SearchResponse
```

---

## 🚀 Quick Start

### Prerequisites
- Docker Desktop
- Docker Compose

### 1. Clone the repository
```bash
git clone https://github.com/vc74/Ai-search-engine.git
cd Ai-search-engine
```

### 2. Configure environment
```bash
cd ai-search-engine
cp .env.example .env
```

Edit `.env` — the only required setting is the MCP URL (already set by default):
```env
MCP_BASE_URL=http://mcp-search:8000
MCP_TIMEOUT_SECONDS=15.0
```

### 3. Build and start all services
```bash
cd ai-search-engine
docker compose up --build -d
```

> **Note:** The first build compiles `free-search-mcp` from Rust source (~10–15 minutes). Subsequent starts use cached images.

### 4. Open the app
```
http://localhost:3000
```

---

## 🔧 Services

| Service | Container | Port | Description |
|---|---|---|---|
| **Frontend** | `ai_frontend` | 3000 | nginx serving the React-inspired UI |
| **Python API** | `ai_python` | 8000 | FastAPI — classification + MCP orchestration |
| **MCP Search** | `ai_mcp_search` | 8001 | `free-search-mcp` — DuckDuckGo/Bing/Seznam |
| **PostgreSQL** | `ai_postgres` | 5432 | Search history + sector embeddings |
| **Go Orchestrator** | `ai_go` | 8080 | Common Crawl orchestration (available, not used in active path) |
| **Rust Engine** | `ai_rust` | 9000 | Common Crawl domain discovery (available, not used in active path) |

---

## 🧠 Sector Classification

The system classifies every query against **200 topic sectors** using BGE embeddings:

| Sector Group | Examples |
|---|---|
| Information Technology | AI/ML, Cybersecurity, Cloud, Web Dev, NLP |
| Medicine & Healthcare | Cardiology, Oncology, Genomics, Radiology |
| Engineering | Robotics, Aerospace, Semiconductor, Civil |
| Finance & Economics | Fintech, Investment Banking, DeFi, ESG |
| Sciences | Astrophysics, Particle Physics, Biochemistry |
| Agriculture | Precision AgTech, Aquaculture, Food Safety |
| Law & Policy | IP Law, Data Privacy, International Law |
| Arts & Humanities | Architecture, Linguistics, Film, Philosophy |

Classification is **metadata only** — it does not gate the MCP search call. Every query gets real web results regardless of sector.

---

## 🔌 API

### Search
```bash
POST http://localhost:8000/api/v1/search
Content-Type: application/json

{
  "query": "How does a PID controller work?",
  "sector": "auto",
  "filters": {}
}
```

**Response:**
```json
{
  "search_id": "de471ad5-17a7-4858-88bc",
  "summary": {
    "query": "How does a PID controller work?",
    "intent": "informational",
    "top_sector": "auto",
    "total_results": 5,
    "processing_time_ms": 5391,
    "summary_text": "MCP returned 5 results..."
  },
  "results": [
    {
      "title": "PID Controller Explained: Types, What It Is & How It Works",
      "url": "https://www.gicindia.com/what-is-pid-controller",
      "description": "It ensures stable operations, reduces errors...",
      "similarity_score": 1.029,
      "source_type": "mcp_web"
    }
  ]
}
```

### Health
```bash
GET http://localhost:8000/health
# → {"status": "healthy", "model_loaded": true}
```

### Search History
```bash
GET http://localhost:8000/api/v1/search/history?limit=20
```

---

## 🧪 Tests

```bash
cd python-query-service-corrected

# Run all tests
python -m pytest tests/ -v

# Run MCP-specific tests
python -m pytest tests/test_mcp_only_search.py tests/test_phase2c.py -v
```

**Test coverage:**
- ✅ Known-sector queries call MCP, never Go
- ✅ Unknown-sector queries call MCP, never Go
- ✅ MCP unavailable → HTTP 503
- ✅ Empty MCP results → HTTP 200, empty list
- ✅ All results have `source_type=mcp_web`
- ✅ Go orchestrator never imported in search route
- ✅ 200-sector classifier tests (aggregate, classify, threshold)

---

## 📁 Project Structure

```
Ai-search-engine/
│
├── ai-search-engine/
│   ├── docker-compose.yml          # All 6 services
│   ├── .env.example                # Environment template
│   ├── frontend/                   # nginx + HTML/CSS/JS UI
│   │   ├── index.html              # Single-page application
│   │   ├── styles/main.css
│   │   └── services/api.js         # API client
│   ├── mcp-search/
│   │   └── Dockerfile              # Builds free-search-mcp from Rust source
│   ├── database/
│   │   ├── schema.sql              # PostgreSQL + pgvector schema
│   │   ├── migrations/             # 002_200_sectors_and_queries.sql
│   │   └── seed.sql
│   ├── artifacts/
│   │   ├── sectors.json            # 200 sector descriptions
│   │   ├── queries.json            # 2,000 representative queries
│   │   └── sector_queries_2000.json
│   ├── go-service/                 # Go search orchestrator
│   └── rust-engine/                # Rust Common Crawl engine
│
└── python-query-service-corrected/
    ├── app/
    │   ├── main.py                 # FastAPI lifespan
    │   ├── api/routes/search.py    # MCP-only search endpoint
    │   ├── mcp_search/             # MCP client, normalizer, search
    │   │   ├── client.py
    │   │   ├── normalizer.py
    │   │   └── search.py
    │   ├── services/
    │   │   ├── json_sector_classifier.py   # 200-sector BGE classifier
    │   │   ├── sector_classifier_v2.py     # pgvector DB classifier
    │   │   └── knowledge_expander.py       # Saves queries to queries.json
    │   ├── schemas/search.py               # SearchRequest / SearchResponse
    │   └── core/config.py                  # Settings from .env
    ├── tests/
    │   ├── test_mcp_only_search.py
    │   ├── test_phase2c.py
    │   └── test_pure.py
    └── requirements.txt
```

---

## 🌐 MCP Integration

This project uses [`sweetcornna/free-search-mcp`](https://github.com/sweetcornna/free-search-mcp) — a Rust-based MCP server providing **free web search** with no API key required.

| Property | Value |
|---|---|
| Search engines | DuckDuckGo, Bing, YahooJP, Seznam |
| API key required | No |
| Endpoint | `POST /v1/ask` |
| Transport | Streamable HTTP |
| Binary size | ~20 MB |
| Response format | `passages[]` + `sources[]` with real URLs |

**Note on rate limits:** The free public search APIs have undocumented rate limits. For production use, add request caching or use the optional paid engines (SerpBase).

---

## ⚙️ Environment Variables

| Variable | Default | Description |
|---|---|---|
| `MCP_BASE_URL` | `http://mcp-search:8000` | Internal MCP service URL |
| `MCP_TIMEOUT_SECONDS` | `15.0` | Per-request timeout |
| `MCP_TOKEN` | *(empty)* | Optional Bearer token |
| `DATABASE_URL` | `postgresql://...` | PostgreSQL connection |
| `EMBEDDING_MODEL` | `BAAI/bge-small-en-v1.5` | BGE sector classifier model |
| `SECTOR_CLASSIFY_THRESHOLD` | `0.45` | Sector confidence threshold |

---

## 📄 License

MIT
