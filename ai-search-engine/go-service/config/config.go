package config

import (
	"log/slog"
	"os"
	"strconv"
)

type Config struct {
	Port       string
	DBURL      string
	RustURL    string
	CCCrawlID  string
	TimeoutSec int
}

func Load() *Config {
	timeout := 30
	if v := os.Getenv("REQUEST_TIMEOUT_SEC"); v != "" {
		if n, err := strconv.Atoi(v); err == nil && n > 0 {
			timeout = n
		}
	}
	cfg := &Config{
		Port:       getEnv("PORT", "8080"),
		DBURL:      getDBURL(),
		RustURL:    getEnv("RUST_URL", "http://localhost:9000"),
		CCCrawlID:  getEnv("CC_CRAWL_ID", "CC-MAIN-2025-18"),
		TimeoutSec: timeout,
	}
	slog.Info("config loaded", "port", cfg.Port, "rust_url", cfg.RustURL, "cc_crawl_id", cfg.CCCrawlID)
	return cfg
}

// getDBURL reads DATABASE_URL first (set by docker-compose), falls back to DB_URL,
// then to a local default. This prevents the silent DB-disabled bug in Docker.
func getDBURL() string {
	for _, key := range []string{"DATABASE_URL", "DB_URL"} {
		if v := os.Getenv(key); v != "" {
			return v
		}
	}
	return "postgresql://postgres:postgres@localhost:5432/ai_search_engine"
}

func getEnv(key, def string) string {
	if v := os.Getenv(key); v != "" {
		return v
	}
	return def
}
