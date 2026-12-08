# Entity Relationship Diagram — ai_search_engine

## Notation

```
[TABLE_NAME]
  PK  column_name   : type
  FK  column_name   : type  --> referenced_table(column)
      column_name   : type
```

Relationships are listed after each table under **Relations**.

---

## Tables

```
[sectors]
  PK  id           : SERIAL
      sector_name  : VARCHAR(100)  UNIQUE NOT NULL
      sector_code  : VARCHAR(20)   UNIQUE NOT NULL
      description  : TEXT
      is_active    : BOOLEAN        DEFAULT true
      created_at   : TIMESTAMPTZ    DEFAULT now()

Relations:
  1──* categories      (categories.sector_id  → sectors.id)
  1──* domain_registry (domain_registry.sector_id → sectors.id)
  1──* search_queries  (search_queries.detected_sector → sectors.id)
  1──* search_results  (search_results.sector_id → sectors.id)


[categories]
  PK  id            : SERIAL
  FK  sector_id     : INT  --> sectors(id)  ON DELETE CASCADE
      category_name : VARCHAR(100) NOT NULL
      description   : TEXT
      is_active     : BOOLEAN       DEFAULT true
      created_at    : TIMESTAMPTZ   DEFAULT now()

Relations:
  *──1 sectors         (sector_id → sectors.id)
  1──* domain_registry (domain_registry.category_id → categories.id)
  1──* search_queries  (search_queries.detected_category → categories.id)
  1──* search_results  (search_results.category_id → categories.id)


[domain_registry]
  PK  id                  : SERIAL
  FK  sector_id           : INT  --> sectors(id)
  FK  category_id         : INT  --> categories(id)  (nullable)
      domain_name         : VARCHAR(255) UNIQUE NOT NULL
      domain_related_url  : TEXT
      domain_type         : VARCHAR(50)  DEFAULT 'verified'
      verification_status : VARCHAR(50)  DEFAULT 'verified'
      trust_score         : FLOAT        DEFAULT 0.5
      is_active           : BOOLEAN      DEFAULT true
      created_at          : TIMESTAMPTZ  DEFAULT now()
      updated_at          : TIMESTAMPTZ  DEFAULT now()

Relations:
  *──1 sectors     (sector_id  → sectors.id)
  *──1 categories  (category_id → categories.id)
  1──* domain_urls   (domain_urls.domain_id   → domain_registry.id)
  1──* crawl_indexes (crawl_indexes.domain_id → domain_registry.id)
  1──* search_results (search_results.domain_id → domain_registry.id)


[domain_urls]
  PK  id              : SERIAL
  FK  domain_id       : INT  --> domain_registry(id)  ON DELETE CASCADE
      each_tech_url   : TEXT NOT NULL
      url_type        : VARCHAR(50)  DEFAULT 'page'
      crawl_status    : VARCHAR(50)  DEFAULT 'pending'
      last_crawled_at : TIMESTAMPTZ  (nullable)
      created_at      : TIMESTAMPTZ  DEFAULT now()

Relations:
  *──1 domain_registry (domain_id → domain_registry.id)


[crawl_indexes]
  PK  id                : SERIAL
  FK  domain_id         : INT  --> domain_registry(id)  ON DELETE CASCADE
      index_name        : VARCHAR(100)
      index_url         : TEXT
      crawl_timestamp   : TIMESTAMPTZ  (nullable)
      parquet_file_path : TEXT
      crawl_status      : VARCHAR(50)  DEFAULT 'pending'
      created_at        : TIMESTAMPTZ  DEFAULT now()

Relations:
  *──1 domain_registry (domain_id → domain_registry.id)


[search_queries]
  PK  id                 : UUID  DEFAULT gen_random_uuid()
  FK  detected_sector    : INT   --> sectors(id)    (nullable)
  FK  detected_category  : INT   --> categories(id) (nullable)
      user_query         : TEXT NOT NULL
      normalized_query   : TEXT
      detected_intent    : VARCHAR(100)
      created_at         : TIMESTAMPTZ DEFAULT now()
      processing_time_ms : INT

Relations:
  *──1 sectors     (detected_sector   → sectors.id)
  *──1 categories  (detected_category → categories.id)
  1──* search_results   (search_results.search_query_id   → search_queries.id)
  1──* search_snapshots (search_snapshots.search_query_id → search_queries.id)


[search_results]
  PK  id                  : UUID  DEFAULT gen_random_uuid()
  FK  search_query_id     : UUID  --> search_queries(id)   ON DELETE CASCADE
  FK  domain_id           : INT   --> domain_registry(id)  (nullable)
  FK  sector_id           : INT   --> sectors(id)          (nullable)
  FK  category_id         : INT   --> categories(id)       (nullable)
      result_title        : TEXT
      result_url          : TEXT NOT NULL
      result_description  : TEXT
      similarity_score    : FLOAT  DEFAULT 0.0
      relevance_score     : FLOAT  DEFAULT 0.0
      verification_status : VARCHAR(50) DEFAULT 'candidate'
      source_type         : VARCHAR(50) DEFAULT 'web'
      embedding           : vector(384)
      created_at          : TIMESTAMPTZ DEFAULT now()

Relations:
  *──1 search_queries   (search_query_id → search_queries.id)
  *──1 domain_registry  (domain_id       → domain_registry.id)
  *──1 sectors          (sector_id       → sectors.id)
  *──1 categories       (category_id     → categories.id)


[search_snapshots]
  PK  id              : UUID  DEFAULT gen_random_uuid()
  FK  search_query_id : UUID  --> search_queries(id)  ON DELETE CASCADE
      snapshot_name   : VARCHAR(255)
      result_count    : INT   DEFAULT 0
      snapshot_data   : JSONB DEFAULT '{}'
      created_at      : TIMESTAMPTZ DEFAULT now()

Relations:
  *──1 search_queries (search_query_id → search_queries.id)
```

---

## Relationship Summary

```
sectors ──────────────────────────────────────────────────────────┐
  │  1:N  categories                                              │
  │  1:N  domain_registry                                         │
  │  1:N  search_queries  (detected_sector)                       │
  │  1:N  search_results  (sector_id)                             │
  └───────────────────────────────────────────────────────────────┘

categories ───────────────────────────────────────────────────────┐
  │  N:1  sectors         (sector_id)                             │
  │  1:N  domain_registry (category_id)                           │
  │  1:N  search_queries  (detected_category)                     │
  │  1:N  search_results  (category_id)                           │
  └───────────────────────────────────────────────────────────────┘

domain_registry ──────────────────────────────────────────────────┐
  │  N:1  sectors       (sector_id)                               │
  │  N:1  categories    (category_id)                             │
  │  1:N  domain_urls   (domain_id)                               │
  │  1:N  crawl_indexes (domain_id)                               │
  │  1:N  search_results (domain_id)                              │
  └───────────────────────────────────────────────────────────────┘

search_queries ───────────────────────────────────────────────────┐
  │  N:1  sectors     (detected_sector)                           │
  │  N:1  categories  (detected_category)                         │
  │  1:N  search_results   (search_query_id)                      │
  │  1:N  search_snapshots (search_query_id)                      │
  └───────────────────────────────────────────────────────────────┘

search_results ───────────────────────────────────────────────────┐
  │  N:1  search_queries   (search_query_id)                      │
  │  N:1  domain_registry  (domain_id)                            │
  │  N:1  sectors          (sector_id)                            │
  │  N:1  categories       (category_id)                          │
  └───────────────────────────────────────────────────────────────┘

search_snapshots ─────────────────────────────────────────────────┐
  │  N:1  search_queries (search_query_id)                        │
  └───────────────────────────────────────────────────────────────┘

domain_urls ──────────────────────────────────────────────────────┐
  │  N:1  domain_registry (domain_id)                             │
  └───────────────────────────────────────────────────────────────┘

crawl_indexes ────────────────────────────────────────────────────┐
  │  N:1  domain_registry (domain_id)                             │
  └───────────────────────────────────────────────────────────────┘
```

---

## Indexes

| Index name                       | Table            | Column(s)       | Type     |
|----------------------------------|------------------|-----------------|----------|
| idx_domain_registry_sector       | domain_registry  | sector_id       | BTREE    |
| idx_domain_registry_category     | domain_registry  | category_id     | BTREE    |
| idx_domain_registry_name         | domain_registry  | domain_name     | BTREE    |
| idx_search_results_query         | search_results   | search_query_id | BTREE    |
| idx_search_results_sector        | search_results   | sector_id       | BTREE    |
| idx_search_queries_created       | search_queries   | created_at      | BTREE    |
| idx_search_results_embedding     | search_results   | embedding       | IVFFlat  |

The `idx_search_results_embedding` index uses `vector_cosine_ops` with `lists = 100`, enabling approximate nearest-neighbour search via pgvector.
