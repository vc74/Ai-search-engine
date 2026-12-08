package handler

import (
	"encoding/json"
	"log/slog"
	"net/http"

	"ai-search-engine/go-service/internal/commoncrawl"
)

type CCHandler struct {
	CC *commoncrawl.Client
}

type ccSearchRequest struct {
	Domain     string `json:"domain"`
	MaxResults int    `json:"max_results"`
}

func (h *CCHandler) ServeHTTP(w http.ResponseWriter, r *http.Request) {
	if r.Method != http.MethodPost {
		http.Error(w, "method not allowed", http.StatusMethodNotAllowed)
		return
	}
	var req ccSearchRequest
	if err := json.NewDecoder(r.Body).Decode(&req); err != nil {
		http.Error(w, "invalid JSON", http.StatusBadRequest)
		return
	}
	results, err := h.CC.SearchDomain(r.Context(), req.Domain, req.MaxResults)
	if err != nil {
		slog.Warn("CC handler error", "error", err)
		w.Header().Set("Content-Type", "application/json")
		json.NewEncoder(w).Encode(map[string]interface{}{"results": []interface{}{}, "error": err.Error()})
		return
	}
	w.Header().Set("Content-Type", "application/json")
	json.NewEncoder(w).Encode(map[string]interface{}{"results": results, "total": len(results)})
}
