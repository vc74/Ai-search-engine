package orchestrator

import (
	"context"
	"log/slog"
	"net/url"
	"strings"
	"sync"
	"time"

	"ai-search-engine/go-service/internal/commoncrawl"
	"ai-search-engine/go-service/internal/db"
	"ai-search-engine/go-service/internal/rust"
)

// QueryRequest is the payload received from Python.
type QueryRequest struct {
	Query           string   `json:"query"`
	OriginalQuery   string   `json:"original_query"`
	NormalizedQuery string   `json:"normalized_query"`
	Keywords        []string `json:"keywords"`
	Topic           string   `json:"topic"`
	Category        string   `json:"category"`
	Sector          string   `json:"sector"`
	Intent          string   `json:"intent"`
	QueryID         string   `json:"query_id"`
	Confidence      float64  `json:"confidence"`
}

func (r QueryRequest) resolvedQuery() string {
	if r.Query != "" {
		return r.Query
	}
	return r.OriginalQuery
}

// SearchResult is one item returned to Python.
type SearchResult struct {
	ResultTitle        string  `json:"result_title"`
	ResultURL          string  `json:"result_url"`
	ResultDescription  string  `json:"result_description"`
	Domain             string  `json:"domain"`
	Sector             string  `json:"sector"`
	SimilarityScore    float64 `json:"similarity_score"`
	VerificationStatus string  `json:"verification_status"`
	SourceType         string  `json:"source_type"`
}

// SearchResponse is the full payload returned to Python.
type SearchResponse struct {
	QueryID  string         `json:"query_id"`
	Results  []SearchResult `json:"results"`
	Total    int            `json:"total"`
	Sector   string         `json:"sector"`
	Metadata map[string]any `json:"metadata"`
}

// Orchestrator fans out to DB and Rust concurrently.
type Orchestrator struct {
	db   *db.Store
	cc   *commoncrawl.Client
	rust *rust.Client
}

// New creates an Orchestrator.
func New(store *db.Store, cc *commoncrawl.Client, rustClient *rust.Client) *Orchestrator {
	return &Orchestrator{db: store, cc: cc, rust: rustClient}
}

// isValidPageURL returns true when u is an absolute HTTP/HTTPS URL with a
// non-empty path (i.e. not just a bare domain homepage like https://example.com
// or https://example.com/).
func isValidPageURL(raw string) bool {
	if raw == "" {
		return false
	}
	u, err := url.Parse(raw)
	if err != nil {
		return false
	}
	if u.Scheme != "http" && u.Scheme != "https" {
		return false
	}
	if u.Host == "" {
		return false
	}
	// Reject bare homepages — path must be non-trivial
	p := strings.TrimRight(u.Path, "/")
	return p != ""
}

// ccURLsForDomain queries the Common Crawl CDX index for real page URLs
// belonging to domain. It returns at most maxPerDomain validated page URLs.
// On any error or timeout it returns an empty slice (graceful degradation).
func (o *Orchestrator) ccURLsForDomain(ctx context.Context, domain string, maxPerDomain int) []string {
	if o.cc == nil {
		return nil
	}
	ccCtx, cancel := context.WithTimeout(ctx, 5*time.Second)
	defer cancel()

	results, err := o.cc.SearchDomain(ccCtx, domain, maxPerDomain*3) // fetch extra to filter
	if err != nil {
		slog.Debug("CC lookup failed", "domain", domain, "error", err)
		return nil
	}

	seen := make(map[string]struct{})
	var out []string
	for _, r := range results {
		u := strings.TrimSpace(r.URL)
		if !isValidPageURL(u) {
			continue
		}
		// Only keep pages with a successful HTTP status (2xx)
		if r.Status != "" && !strings.HasPrefix(r.Status, "2") {
			continue
		}
		// Skip common non-content MIME types
		if strings.Contains(r.MIME, "image/") ||
			strings.Contains(r.MIME, "video/") ||
			strings.Contains(r.MIME, "audio/") ||
			strings.Contains(r.MIME, "font/") {
			continue
		}
		// Deduplicate
		if _, dup := seen[u]; dup {
			continue
		}
		seen[u] = struct{}{}
		out = append(out, u)
		if len(out) >= maxPerDomain {
			break
		}
	}
	return out
}

// Search runs DB and Rust discovery concurrently, then enriches discovered
// domains with real page URLs from Common Crawl.
func (o *Orchestrator) Search(ctx context.Context, req QueryRequest) (*SearchResponse, error) {
	fastCtx, cancel := context.WithTimeout(ctx, 8*time.Second)
	defer cancel()

	var (
		mu         sync.Mutex
		allResults []SearchResult
		wg         sync.WaitGroup
	)

	// Fan-out 1: PostgreSQL domain registry
	if o.db != nil {
		wg.Add(1)
		go func() {
			defer wg.Done()
			domains, err := o.db.QueryDomains(fastCtx, req.Sector, req.Category)
			if err != nil {
				slog.Warn("DB query failed", "error", err)
				return
			}
			mu.Lock()
			defer mu.Unlock()
			for _, d := range domains {
				// Use domain_related_url only if it is a real page URL (non-homepage).
				// Otherwise emit an empty URL — the frontend will show "Source URL unavailable".
				pageURL := ""
				if isValidPageURL(d.DomainRelatedURL) {
					pageURL = d.DomainRelatedURL
				}
				allResults = append(allResults, SearchResult{
					ResultTitle:        d.DomainName,
					ResultURL:          pageURL,
					ResultDescription:  d.CategoryName + " - " + d.DomainType,
					Domain:             d.DomainName,
					Sector:             d.SectorCode,
					SimilarityScore:    d.TrustScore,
					VerificationStatus: d.VerificationStatus,
					SourceType:         "database",
				})
			}
		}()
	}

	// Fan-out 2: Rust domain discovery.
	// keywords must never be nil -- always serialize as [].
	kws := req.Keywords
	if len(kws) == 0 {
		kws = []string{}
	}

	// Collect Rust domain candidates into a local slice first so we can
	// fan-out CC lookups concurrently afterwards.
	type rustCandidate struct {
		domain string
		sector string
		score  float64
	}
	var rustCandidates []rustCandidate

	wg.Add(1)
	go func() {
		defer wg.Done()
		rustResp, err := o.rust.Discover(fastCtx, rust.DiscoveryRequest{
			Keywords: kws,
			Sector:   req.Sector,
			Limit:    20,
		})
		if err != nil || rustResp == nil {
			slog.Warn("Rust discovery failed", "error", err)
			return
		}
		mu.Lock()
		defer mu.Unlock()
		for _, d := range rustResp.Domains {
			rustCandidates = append(rustCandidates, rustCandidate{
				domain: d.Domain,
				sector: d.Sector,
				score:  d.Score,
			})
		}
	}()

	// Wait for DB + Rust to finish before proceeding to CC enrichment.
	wg.Wait()

	// Fan-out 3: Common Crawl page-URL enrichment for each Rust candidate.
	//
	// Rules:
	//   - Cap CC domains to 10 to avoid runaway latency (the outer fastCtx
	//     already has 8 s; each CC call gets its own 5 s sub-timeout).
	//   - Run all CC calls concurrently.
	//   - Use at most 3 real page URLs per domain.
	//   - If CC returns nothing for a domain, emit that result with an empty URL.
	//   - Never fabricate "https://" + domain.
	const maxCCDomains = 10
	const maxURLsPerDomain = 3

	ccDomains := rustCandidates
	if len(ccDomains) > maxCCDomains {
		ccDomains = ccDomains[:maxCCDomains]
	}

	type ccResult struct {
		candidate rustCandidate
		urls      []string
	}
	ccResults := make([]ccResult, len(ccDomains))
	var ccWg sync.WaitGroup
	for i, cand := range ccDomains {
		ccWg.Add(1)
		go func(idx int, c rustCandidate) {
			defer ccWg.Done()
			pageURLs := o.ccURLsForDomain(fastCtx, c.domain, maxURLsPerDomain)
			ccResults[idx] = ccResult{candidate: c, urls: pageURLs}
		}(i, cand)
	}
	ccWg.Wait()

	// Deduplicate URLs across all CC results before appending to allResults.
	seenURLs := make(map[string]struct{})
	// Pre-seed with any URLs already in allResults (from DB).
	for _, r := range allResults {
		if r.ResultURL != "" {
			seenURLs[strings.ToLower(r.ResultURL)] = struct{}{}
		}
	}

	for _, cr := range ccResults {
		if len(cr.urls) == 0 {
			// CC returned nothing for this domain — emit with empty URL.
			allResults = append(allResults, SearchResult{
				ResultTitle:        cr.candidate.domain,
				ResultURL:          "", // frontend shows "Source URL unavailable"
				ResultDescription:  "",
				Domain:             cr.candidate.domain,
				Sector:             cr.candidate.sector,
				SimilarityScore:    cr.candidate.score,
				VerificationStatus: "candidate",
				SourceType:         "rust_discovery",
			})
			continue
		}
		for _, pageURL := range cr.urls {
			key := strings.ToLower(pageURL)
			if _, dup := seenURLs[key]; dup {
				continue
			}
			seenURLs[key] = struct{}{}

			// Derive a human-readable title from the URL path.
			title := pageTitleFromURL(pageURL, cr.candidate.domain)

			allResults = append(allResults, SearchResult{
				ResultTitle:        title,
				ResultURL:          pageURL, // exact CC page URL — never fabricated
				ResultDescription:  "",
				Domain:             cr.candidate.domain,
				Sector:             cr.candidate.sector,
				SimilarityScore:    cr.candidate.score,
				VerificationStatus: "candidate",
				SourceType:         "common_crawl",
			})
		}
	}

	if len(allResults) > 100 {
		allResults = allResults[:100]
	}

	return &SearchResponse{
		QueryID: req.QueryID,
		Results: allResults,
		Total:   len(allResults),
		Sector:  req.Sector,
		Metadata: map[string]any{
			"query":  req.resolvedQuery(),
			"intent": req.Intent,
		},
	}, nil
}

// pageTitleFromURL derives a readable title from a URL path segment.
// e.g. "https://github.com/golang/go/issues/1234" → "golang/go/issues/1234"
// Falls back to the domain name if the path is empty.
func pageTitleFromURL(raw, domain string) string {
	u, err := url.Parse(raw)
	if err != nil {
		return domain
	}
	path := strings.Trim(u.Path, "/")
	if path == "" {
		return domain
	}
	// Use last two path segments for brevity when path is long.
	parts := strings.Split(path, "/")
	if len(parts) > 2 {
		return strings.Join(parts[len(parts)-2:], "/")
	}
	return path
}
