package commoncrawl

import (
	"bufio"
	"context"
	"encoding/json"
	"fmt"
	"log/slog"
	"net/http"
	"net/url"
	"strings"
	"time"
)

const cdxBase = "https://index.commoncrawl.org"

type CCResult struct {
	URL       string `json:"url"`
	Timestamp string `json:"timestamp"`
	MIME      string `json:"mime"`
	Status    string `json:"status"`
	Domain    string `json:"domain"`
}

type Client struct {
	HTTP    *http.Client
	CrawlID string
}

func NewClient(crawlID string, timeout time.Duration) *Client {
	return &Client{
		HTTP:    &http.Client{Timeout: timeout},
		CrawlID: crawlID,
	}
}

func (c *Client) SearchDomain(ctx context.Context, domain string, maxResults int) ([]CCResult, error) {
	if maxResults <= 0 {
		maxResults = 10
	}
	endpoint := fmt.Sprintf("%s/%s-index", cdxBase, c.CrawlID)
	params := url.Values{}
	params.Set("url", domain+"/*")
	params.Set("output", "json")
	params.Set("limit", fmt.Sprintf("%d", maxResults))
	params.Set("fl", "url,timestamp,mime,status")

	reqURL := endpoint + "?" + params.Encode()
	slog.Debug("CC request", "url", reqURL)

	req, err := http.NewRequestWithContext(ctx, http.MethodGet, reqURL, nil)
	if err != nil {
		return nil, err
	}
	resp, err := c.HTTP.Do(req)
	if err != nil {
		return nil, fmt.Errorf("CC request failed: %w", err)
	}
	defer resp.Body.Close()
	if resp.StatusCode != http.StatusOK {
		return nil, fmt.Errorf("CC returned status %d", resp.StatusCode)
	}

	var results []CCResult
	scanner := bufio.NewScanner(resp.Body)
	for scanner.Scan() {
		line := strings.TrimSpace(scanner.Text())
		if line == "" {
			continue
		}
		var entry map[string]string
		if err := json.Unmarshal([]byte(line), &entry); err != nil {
			continue
		}
		results = append(results, CCResult{
			URL:       entry["url"],
			Timestamp: entry["timestamp"],
			MIME:      entry["mime"],
			Status:    entry["status"],
			Domain:    domain,
		})
	}
	return results, scanner.Err()
}
