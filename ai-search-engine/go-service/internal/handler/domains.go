package handler

import (
	"encoding/json"
	"log/slog"
	"net/http"

	"ai-search-engine/go-service/internal/db"
)

type DomainsHandler struct {
	Store *db.Store
}

func (h *DomainsHandler) ServeHTTP(w http.ResponseWriter, r *http.Request) {
	sector := r.URL.Query().Get("sector")
	category := r.URL.Query().Get("category")
	domains, err := h.Store.QueryDomains(r.Context(), sector, category)
	if err != nil {
		slog.Error("domains query error", "error", err)
		http.Error(w, "db error", http.StatusInternalServerError)
		return
	}
	w.Header().Set("Content-Type", "application/json")
	json.NewEncoder(w).Encode(map[string]interface{}{"domains": domains, "total": len(domains)})
}
