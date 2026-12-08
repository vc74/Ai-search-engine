# API Reference

---

## Python Service — port 8000

Base URL: `http://localhost:8000`

Interactive docs: `http://localhost:8000/docs` (Swagger UI)

---

### POST /api/v1/search

Execute a full AI-powered search.

**Request body**
```json
{
  "query": "string",
  "sector": "technology | medical | both | auto",
  "filters": {
    "verified_only": false,
    "result_type": "string",
    "language": "en",
    "sort_by": "relevance"
  }
}
```

**Response**
```json
{
  "search_id": "3fa85f64-5717-4562-b3fc-2c963f66afa6",
  "summary": {
    "query": "string",
    "normalized_query": "string",
    "intent": "informational | navigational | transactional",
    "top_sector": "technology | medical",
    "other_sector": "technology | medical | null",
    "sectors_searched": ["technology"],
    "total_results": 18,
    "processing_time_ms": 1240,
    "summary_text": "string"
  },
  "results": [
    {
      "id": "uuid",
      "title": "string",
      "url": "https://example.com/page",
      "domain": "example.com",
      "sector": "technology",
      "category": "AI",
      "description": "string",
      "similarity_score": 0.87,
      "relevance_score": 0.91,
      "trust_score": 0.97,
      "verification_status": "verified | candidate",
      "source_type": "common_crawl | database",
      "thumbnail": "string | null",
      "language": "en",
      "crawl_timestamp": "2025-01-01T00:00:00Z"
    }
  ]
}
```

**Example**
```bash
curl -X POST http://localhost:8000/api/v1/search \
  -H "Content-Type: application/json" \
  -d '{"query": "machine learning papers", "sector": "technology"}'
```

---

### GET /api/v1/search/{id}

Retrieve a previous search result by its UUID.

**Path parameter:** `id` — UUID returned by `POST /api/v1/search`

**Response:** Same structure as `POST /api/v1/search` response.

**Example**
```bash
curl http://localhost:8000/api/v1/search/3fa85f64-5717-4562-b3fc-2c963f66afa6
```

---

### GET /api/v1/search/history

Return recent searches.

**Query parameters**

| Parameter | Type    | Default | Description              |
|-----------|---------|---------|--------------------------|
| `limit`   | integer | 20      | Maximum results to return |
| `offset`  | integer | 0       | Pagination offset         |

**Response**
```json
{
  "total": 142,
  "items": [
    {
      "search_id": "uuid",
      "query": "string",
      "sector": "technology",
      "total_results": 18,
      "processing_time_ms": 1240,
      "created_at": "2025-01-01T00:00:00Z"
    }
  ]
}
```

---

### GET /api/v1/analytics

Return live analytics from the database.

**Response**
```json
{
  "total_searches": 1420,
  "technology_searches": 820,
  "medical_searches": 490,
  "combined_searches": 110,
  "most_searched_categories": [
    {"category": "AI", "count": 340}
  ],
  "top_domains": [
    {"domain": "arxiv.org", "count": 215}
  ],
  "search_trends": [
    {"date": "2025-01-01", "count": 42}
  ],
  "average_response_time_ms": 1180
}
```

---

### GET /api/v1/snapshots

List all saved snapshots.

**Response**
```json
{
  "total": 5,
  "items": [
    {
      "snapshot_id": "uuid",
      "snapshot_name": "string",
      "query": "string",
      "sector": "technology",
      "result_count": 18,
      "created_at": "2025-01-01T00:00:00Z"
    }
  ]
}
```

---

### POST /api/v1/snapshots

Save a snapshot of a completed search.

**Request body**
```json
{
  "search_id": "3fa85f64-5717-4562-b3fc-2c963f66afa6",
  "snapshot_name": "My AI research snapshot"
}
```

**Response**
```json
{
  "snapshot_id": "uuid",
  "snapshot_name": "My AI research snapshot",
  "created_at": "2025-01-01T00:00:00Z"
}
```

---

### POST /api/v1/query/analyze

Analyse a query without executing a full search. Returns intent and sector classification only.

**Request body**
```json
{
  "query": "string",
  "sector": "auto"
}
```

**Response**
```json
{
  "query": "string",
  "normalized_query": "string",
  "intent": "informational",
  "detected_sector": "technology",
  "confidence": 0.89,
  "keywords": ["machine", "learning"]
}
```

---

### POST /api/v1/discovery/candidates

Discover domain candidates for a query without a full search pipeline.

**Request body**
```json
{
  "query": "string",
  "sector": "technology",
  "limit": 10
}
```

**Response**
```json
{
  "candidates": [
    {
      "domain": "arxiv.org",
      "sector": "technology",
      "trust_score": 0.97,
      "verification_status": "verified"
    }
  ]
}
```

---

### GET /health

Python service health check.

**Response**
```json
{
  "status": "ok",
  "service": "python-query-service",
  "database": "connected | disconnected",
  "go_service": "reachable | unreachable",
  "timestamp": "2025-01-01T00:00:00Z"
}
```

---

## Go Service — port 8080

Base URL: `http://localhost:8080`

---

### POST /internal/query

Execute the full Go orchestration pipeline. Called by the Python service.

**Request body**
```json
{
  "query_id": "uuid",
  "query": "string",
  "normalized_query": "string",
  "intent": "informational",
  "sector": "technology | medical | both | auto",
  "category": "string",
  "filters": {}
}
```

**Response**
```json
{
  "query_id": "uuid",
  "results": [
    {
      "url": "https://arxiv.org/abs/...",
      "domain": "arxiv.org",
      "title": "string",
      "sector": "technology",
      "trust_score": 0.97,
      "verification_status": "verified",
      "source_type": "common_crawl",
      "crawl_timestamp": "2025-01-01T00:00:00Z",
      "mime_type": "text/html",
      "http_status": 200
    }
  ],
  "metadata": {
    "total": 20,
    "duration_ms": 850,
    "sectors_searched": ["technology"],
    "domains_queried": 12,
    "cc_results": 18,
    "db_results": 2
  }
}
```

---

### POST /api/v1/search

Public alias for `/internal/query`. Accepts the same body and returns the same response.

---

### GET /internal/domains

List all registered domains from PostgreSQL.

**Query parameters**

| Parameter | Type   | Description               |
|-----------|--------|---------------------------|
| `sector`  | string | Filter by sector code     |
| `limit`   | int    | Max results (default 100) |

**Response**
```json
{
  "domains": [
    {
      "id": 1,
      "domain_name": "arxiv.org",
      "sector": "technology",
      "category": "AI",
      "trust_score": 0.97,
      "verification_status": "verified",
      "is_active": true
    }
  ]
}
```

---

### POST /internal/common-crawl/search

Query the Common Crawl CDXJ index directly for a URL pattern.

**Request body**
```json
{
  "url": "arxiv.org/*",
  "limit": 50,
  "crawl_id": "CC-MAIN-2025-18"
}
```

**Response**
```json
{
  "results": [
    {
      "url": "https://arxiv.org/abs/2401.00001",
      "timestamp": "20250115120000",
      "mime": "text/html",
      "status": "200",
      "length": 48201
    }
  ],
  "total": 50
}
```

---

### GET /health

### GET /internal/health

Go service health check.

**Response**
```json
{
  "status": "ok",
  "service": "go-orchestrator",
  "database": "connected",
  "rust_engine": "reachable",
  "timestamp": "2025-01-01T00:00:00Z"
}
```

---

## Rust Engine — port 9000

Base URL: `http://localhost:9000`

---

### POST /internal/domain-discovery

Discover domain candidates from Parquet files and in-memory sector data.

**Request body**
```json
{
  "keywords": ["ai", "machine learning"],
  "sector_code": "tech",
  "category": "AI",
  "limit": 20,
  "parquet_path": "/data/domains.parquet"
}
```

Fields `parquet_path` and `category` are optional.

**Response**
```json
{
  "domains": [
    {
      "domain": "arxiv.org",
      "sector": "technology",
      "sector_code": "tech",
      "category": "AI",
      "trust_score": 0.5,
      "verification_status": "candidate",
      "urls": [
        "https://arxiv.org/abs/2401.00001"
      ]
    }
  ],
  "total": 15,
  "duration_ms": 42
}
```

---

### GET /internal/health

Rust engine health check.

**Response**
```json
{
  "status": "ok",
  "service": "rust-engine"
}
```

---

## Common Error Responses

All services return standard HTTP status codes.

| Status | Meaning                       |
|--------|-------------------------------|
| 400    | Bad request / invalid JSON    |
| 404    | Resource not found            |
| 422    | Validation error (Python)     |
| 500    | Internal server error         |
| 503    | Upstream dependency unavailable |

Error body:
```json
{
  "error": "string",
  "detail": "string",
  "timestamp": "2025-01-01T00:00:00Z"
}
```
