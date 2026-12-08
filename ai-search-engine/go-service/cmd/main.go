package main

import (
	"context"
	"log/slog"
	"net/http"
	"os"
	"os/signal"
	"syscall"
	"time"

	"ai-search-engine/go-service/config"
	"ai-search-engine/go-service/internal/commoncrawl"
	"ai-search-engine/go-service/internal/db"
	"ai-search-engine/go-service/internal/handler"
	"ai-search-engine/go-service/internal/orchestrator"
	"ai-search-engine/go-service/internal/rust"
)

func main() {
	slog.SetDefault(slog.New(slog.NewTextHandler(os.Stdout, &slog.HandlerOptions{Level: slog.LevelInfo})))
	cfg := config.Load()

	timeout := time.Duration(cfg.TimeoutSec) * time.Second
	ctx := context.Background()

	// DB pool (graceful degradation if unavailable)
	var store *db.Store
	pool, err := db.InitPool(ctx, cfg.DBURL)
	if err != nil {
		slog.Warn("postgres unavailable; DB features disabled", "error", err)
	} else {
		store = db.NewStore(pool)
	}

	ccClient := commoncrawl.NewClient(cfg.CCCrawlID, timeout)
	rustClient := rust.NewClient(cfg.RustURL, timeout)

	orch := orchestrator.New(store, ccClient, rustClient)

	mux := http.NewServeMux()
	mux.HandleFunc("/health", handler.Health)
	mux.HandleFunc("/internal/health", handler.Health)
	mux.Handle("/internal/query", &handler.QueryHandler{Orch: orch})
	mux.Handle("/api/v1/search", &handler.QueryHandler{Orch: orch})
	if store != nil {
		mux.Handle("/internal/domains", &handler.DomainsHandler{Store: store})
	}
	mux.Handle("/internal/common-crawl/search", &handler.CCHandler{CC: ccClient})

	srv := &http.Server{
		Addr:         ":" + cfg.Port,
		Handler:      mux,
		ReadTimeout:  timeout,
		WriteTimeout: timeout + 5*time.Second,
	}

	slog.Info("starting go-orchestrator", "port", cfg.Port)
	go func() {
		if err := srv.ListenAndServe(); err != nil && err != http.ErrServerClosed {
			slog.Error("server error", "error", err)
			os.Exit(1)
		}
	}()

	quit := make(chan os.Signal, 1)
	signal.Notify(quit, syscall.SIGINT, syscall.SIGTERM)
	<-quit
	slog.Info("shutting down")
	shutCtx, shutCancel := context.WithTimeout(ctx, 10*time.Second)
	defer shutCancel()
	srv.Shutdown(shutCtx)
}
