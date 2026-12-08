package handler

import (
	"encoding/json"
	"log/slog"
	"net/http"

	"ai-search-engine/go-service/internal/orchestrator"
)

type QueryHandler struct {
	Orch *orchestrator.Orchestrator
}

func (h *QueryHandler) ServeHTTP(w http.ResponseWriter, r *http.Request) {
	if r.Method != http.MethodPost {
		http.Error(w, "method not allowed", http.StatusMethodNotAllowed)
		return
	}
	var req orchestrator.QueryRequest
	if err := json.NewDecoder(r.Body).Decode(&req); err != nil {
		http.Error(w, "invalid JSON: "+err.Error(), http.StatusBadRequest)
		return
	}
	slog.Info("query", "query", req.NormalizedQuery, "sector", req.Sector)
	resp, err := h.Orch.Search(r.Context(), req)
	if err != nil {
		slog.Error("orchestrator error", "error", err)
		http.Error(w, "orchestrator error", http.StatusInternalServerError)
		return
	}
	w.Header().Set("Content-Type", "application/json")
	json.NewEncoder(w).Encode(resp)
}
