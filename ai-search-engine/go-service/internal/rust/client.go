package rust

import (
	"bytes"
	"context"
	"encoding/json"
	"fmt"
	"log/slog"
	"net/http"
	"strings"
	"time"
)

type DiscoveryRequest struct {
	Keywords []string `json:"keywords"`
	Sector   string   `json:"sector"`
	Limit    int      `json:"limit"`
}

type DiscoveredDomain struct {
	Domain   string  `json:"domain"`
	Sector   string  `json:"sector"`
	Category string  `json:"category"`
	Score    float64 `json:"score"`
}

type DiscoveryResponse struct {
	Domains []DiscoveredDomain `json:"domains"`
}

type Client struct {
	HTTP    *http.Client
	BaseURL string
}

func NewClient(baseURL string, timeout time.Duration) *Client {
	return &Client{
		HTTP:    &http.Client{Timeout: timeout},
		BaseURL: strings.TrimRight(baseURL, "/"),
	}
}

func (c *Client) Discover(ctx context.Context, req DiscoveryRequest) (*DiscoveryResponse, error) {
	body, err := json.Marshal(req)
	if err != nil {
		return nil, err
	}
	httpReq, err := http.NewRequestWithContext(ctx, http.MethodPost,
		c.BaseURL+"/internal/domain-discovery", bytes.NewReader(body))
	if err != nil {
		return nil, err
	}
	httpReq.Header.Set("Content-Type", "application/json")
	resp, err := c.HTTP.Do(httpReq)
	if err != nil {
		slog.Warn("Rust engine unavailable", "error", err)
		return &DiscoveryResponse{}, nil // degrade gracefully
	}
	defer resp.Body.Close()
	if resp.StatusCode != http.StatusOK {
		slog.Warn("Rust engine error", "status", resp.StatusCode)
		return &DiscoveryResponse{}, nil
	}
	var result DiscoveryResponse
	if err := json.NewDecoder(resp.Body).Decode(&result); err != nil {
		return nil, fmt.Errorf("decode rust response: %w", err)
	}
	return &result, nil
}
