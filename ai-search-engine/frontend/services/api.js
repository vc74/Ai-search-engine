/* ============================================================
   API Service — all fetch wrappers for the Python backend
   ============================================================ */

const BASE_URL = 'http://localhost:8000';

async function request(method, path, body = null) {
  const opts = {
    method,
    headers: { 'Content-Type': 'application/json' },
  };
  if (body) opts.body = JSON.stringify(body);
  const res = await fetch(BASE_URL + path, opts);
  if (!res.ok) {
    const err = await res.json().catch(() => ({ detail: res.statusText }));
    throw new Error(err.detail || `HTTP ${res.status}`);
  }
  return res.json();
}

export const api = {
  // ── Search ────────────────────────────────────────────────
  search(query, sector = 'auto', filters = {}) {
    return request('POST', '/api/v1/search', { query, sector, filters });
  },

  getSearch(id) {
    return request('GET', `/api/v1/search/${id}`);
  },

  getHistory(limit = 20) {
    return request('GET', `/api/v1/search/history?limit=${limit}`);
  },

  // ── Analytics ─────────────────────────────────────────────
  getAnalytics() {
    return request('GET', '/api/v1/analytics');
  },

  // ── Snapshots ─────────────────────────────────────────────
  getSnapshots(limit = 50) {
    return request('GET', `/api/v1/snapshots?limit=${limit}`);
  },

  getSnapshot(id) {
    return request('GET', `/api/v1/snapshots/${id}`);
  },

  createSnapshot(searchId, name) {
    return request('POST', '/api/v1/snapshots', { search_id: searchId, snapshot_name: name });
  },

  // ── Health ────────────────────────────────────────────────
  health() {
    return request('GET', '/health');
  },

  async goHealth() {
    try {
      const res = await fetch('http://localhost:8080/internal/health');
      return res.ok ? await res.json() : null;
    } catch { return null; }
  },

  async rustHealth() {
    try {
      const res = await fetch('http://localhost:9000/internal/health');
      return res.ok ? await res.json() : null;
    } catch { return null; }
  },

  // ── Spec aliases ──────────────────────────────────────────
  analytics() {
    return request('GET', '/api/v1/analytics');
  },

  listSnapshots(limit = 20) {
    return request('GET', `/api/v1/snapshots?limit=${limit}`);
  },

  createSnapshotByName(searchQueryId, snapshotName) {
    return request('POST', '/api/v1/snapshots', {
      search_query_id: searchQueryId,
      snapshot_name: snapshotName,
    });
  },

  searchHistory(limit = 20) {
    return request('GET', `/api/v1/search/history?limit=${limit}`);
  },

  analyzeQuery(query) {
    return request('POST', '/api/v1/query/analyze', { query });
  },

  discoveryCandidates(keywords, topic = 'other', limit = 10) {
    return request('POST', '/api/v1/discovery/candidates', { keywords, topic, limit });
  },
};
