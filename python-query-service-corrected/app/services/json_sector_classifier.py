"""
json_sector_classifier.py
─────────────────────────
Tensor-based sector classifier backed by sectors.json and queries.json.

Implements the classification pattern from the project brief:
  - Load sector descriptions from sectors.json
  - Load query records from queries.json
  - Encode sector descriptions with convert_to_tensor=True, normalize_embeddings=True
  - Encode the user query at request time
  - Return top-3 sector matches with cosine similarity scores

This classifier runs entirely in-process (no DB round-trip per request).
It is a complement to SectorClassifierV2 (which queries pgvector), not a
replacement. The existing API response schema and DB classifier are preserved.

Design
------
- One SentenceTransformer instance shared from app.state (never loads a second).
- Sector embeddings computed once at startup and cached as a CPU tensor.
- Thread-safe: tensors are read-only after build; no locks needed.
- Falls back gracefully when JSON files are absent (logs warning, returns empty).

Public API
----------
    SectorCandidate          dataclass for one result row
    JsonSectorClassifier     the classifier class
    build_json_classifier    async factory (reads JSON, encodes, caches)
"""

from __future__ import annotations

import json
import logging
from dataclasses import dataclass, field
from pathlib import Path
from typing import Any

import numpy as np

log = logging.getLogger(__name__)

# Default path — resolved relative to this file's project layout
_DEFAULT_ARTIFACTS = (
    Path(__file__).resolve()
    .parent.parent.parent.parent  # ai-search-engine/
    / "ai-search-engine"
    / "artifacts"
)
# Also try one level up (works when running from python-query-service-corrected/)
_ARTIFACTS_CANDIDATES = [
    Path(__file__).resolve().parent.parent.parent.parent / "ai-search-engine" / "artifacts",
    Path(__file__).resolve().parent.parent.parent.parent.parent / "ai-search-engine" / "artifacts",
    # Docker path: /app/../ai-search-engine/artifacts is not mounted; fall back to
    # a sibling mount or env override handled by build_json_classifier()
]


def _find_artifacts(override: Path | None = None) -> Path | None:
    """Return the first existing artifacts directory, or None."""
    candidates = [override] if override else [] + _ARTIFACTS_CANDIDATES
    for p in candidates:
        if p and p.is_dir() and (p / "sectors.json").exists():
            return p
    return None


@dataclass
class SectorCandidate:
    """One sector match returned by the classifier."""
    rank:        int
    sector_id:   int
    sector_code: str
    sector_name: str
    parent_category: str
    similarity:  float


@dataclass
class ClassificationResult:
    """Top-3 sector matches for a user query."""
    query:      str
    top3:       list[SectorCandidate] = field(default_factory=list)
    best_score: float = 0.0
    is_known:   bool  = False   # True when best_score >= configured threshold
    # Convenience passthrough for existing routing logic
    @property
    def best(self) -> SectorCandidate | None:
        return self.top3[0] if self.top3 else None


class JsonSectorClassifier:
    """
    In-memory sector classifier using pre-computed sector-description embeddings.

    Parameters
    ----------
    model         : loaded SentenceTransformer instance (from app.state)
    sectors       : list of sector dicts loaded from sectors.json
    sector_matrix : np.ndarray shape (200, 384) — L2-normalised, float32
    threshold     : cosine similarity cutoff for is_known (default 0.635,
                    calibrated: 91.2% accuracy, 0 false-negatives on 35+33 samples)
    """

    def __init__(
        self,
        model: Any,
        sectors: list[dict],
        sector_matrix: np.ndarray,
        threshold: float = 0.635,
    ) -> None:
        self._model     = model
        self._sectors   = sectors
        self._matrix    = sector_matrix
        self._threshold = threshold

    # ── Classify ──────────────────────────────────────────────────────────────

    def classify(self, query: str, top_k: int = 3) -> ClassificationResult:
        """
        Encode the user query and return top-k sector matches.

        Parameters
        ----------
        query  : raw or normalized user query string
        top_k  : number of matches to return (default 3)

        Returns
        -------
        ClassificationResult with .top3 populated
        """
        if not query or not query.strip():
            return ClassificationResult(query=query, top3=[], best_score=0.0)

        # Encode with same settings as sector embeddings
        vec: np.ndarray = self._model.encode(
            query,
            convert_to_tensor=False,      # keep as numpy for @ multiply
            normalize_embeddings=True,
            convert_to_numpy=True,
        )
        vec = vec.astype(np.float32)

        # Cosine similarity = dot product (both sides are L2-normalised)
        scores: np.ndarray = self._matrix @ vec   # shape (N,)

        # Top-k indices descending
        top_idx = np.argsort(scores)[::-1][:top_k]

        candidates = []
        for rank, idx in enumerate(top_idx, start=1):
            sec  = self._sectors[idx]
            candidates.append(SectorCandidate(
                rank            = rank,
                sector_id       = sec["id"],
                sector_code     = sec["sector_code"],
                sector_name     = sec["sector_name"],
                parent_category = sec.get("parent_category") or "",
                similarity      = round(float(scores[idx]), 6),
            ))

        return ClassificationResult(
            query      = query,
            top3       = candidates,
            best_score = candidates[0].similarity if candidates else 0.0,
            is_known   = (candidates[0].similarity >= self._threshold) if candidates else False,
        )

    # ── Hot-add a new sector without full reload ───────────────────────────────

    def add_sector(self, sector_dict: dict) -> None:
        """
        Append one new sector to the in-memory index.

        Parameters
        ----------
        sector_dict : dict with keys id, sector_code, sector_name,
                      parent_category, description  (description is used for embedding)

        Thread-safety: numpy array replacement is atomic at the Python level;
        safe for concurrent reads between requests.
        """
        desc_parts = [sector_dict["sector_name"]]
        if sector_dict.get("parent_category"):
            desc_parts.append(sector_dict["parent_category"])
        if sector_dict.get("description"):
            desc_parts.append(sector_dict["description"])
        description = " — ".join(desc_parts)

        vec: np.ndarray = self._model.encode(
            description,
            convert_to_tensor=False,
            normalize_embeddings=True,
            convert_to_numpy=True,
        )
        vec = vec.astype(np.float32).reshape(1, -1)

        # Atomic replacement — readers always see a consistent matrix
        self._sectors = self._sectors + [sector_dict]
        self._matrix  = np.vstack([self._matrix, vec])
        log.info(
            "JsonSectorClassifier: added sector '%s' — matrix now %s",
            sector_dict["sector_code"], self._matrix.shape,
        )


# ── Factory ───────────────────────────────────────────────────────────────────

def build_json_classifier(
    model: Any,
    artifacts_dir: Path | None = None,
    threshold: float = 0.635,
) -> JsonSectorClassifier | None:
    """
    Synchronous factory — reads JSON, encodes sector descriptions, returns
    classifier.  Call once at startup from the lifespan context.

    Supports two sectors.json formats:
      A) {"sectors": [{"id":1, "sector_code":..., ...}, ...]}   (old list format)
      B) {"snake_case_name": "description string", ...}          (new dict format)
    """
    art = _find_artifacts(Path(artifacts_dir) if artifacts_dir else None)
    if art is None:
        log.warning(
            "json_sector_classifier: sectors.json not found in any candidate path — "
            "classifier disabled"
        )
        return None

    sectors_path = art / "sectors.json"
    queries_path = art / "queries.json"

    try:
        payload = json.loads(sectors_path.read_text(encoding="utf-8"))
    except Exception as exc:
        log.error("json_sector_classifier: failed to load sectors.json: %s", exc)
        return None

    # ── Normalise to list[dict] regardless of format ──────────────────────────
    if isinstance(payload, dict) and "sectors" in payload and isinstance(payload["sectors"], list):
        # Format A: {"sectors": [...]}
        sectors: list[dict] = payload["sectors"]
        descriptions = []
        for sec in sectors:
            parts = [sec["sector_name"]]
            if sec.get("parent_category"):
                parts.append(sec["parent_category"])
            if sec.get("description"):
                parts.append(sec["description"])
            descriptions.append(" — ".join(parts))
    elif isinstance(payload, dict) and not ("sectors" in payload and isinstance(payload.get("sectors"), list)):
        # Format B: {"snake_name": "description", ...}  — new sectors.json
        sectors = []
        descriptions = []
        for idx, (key, desc) in enumerate(payload.items(), start=1):
            # Reconstruct a minimal sector dict for SectorCandidate fields
            # Derive human name from description (text before " — ")
            parts = desc.split(" — ", 1)
            sector_name = parts[0].strip()
            parent_cat  = parts[1].strip() if len(parts) > 1 else ""
            sectors.append({
                "id":              idx,
                "sector_code":     key.upper()[:10],   # best-effort code
                "sector_name":     sector_name,
                "parent_category": parent_cat,
                "description":     desc,
            })
            descriptions.append(desc)
    else:
        log.error("json_sector_classifier: unrecognised sectors.json format")
        return None

    n = len(sectors)
    log.info("json_sector_classifier: loaded %d sectors from %s", n, sectors_path)

    if queries_path.exists():
        try:
            qpayload = json.loads(queries_path.read_text(encoding="utf-8"))
            q_count = len(qpayload) if isinstance(qpayload, list) else qpayload.get("total_queries", "?")
            log.info("json_sector_classifier: queries.json present (%s queries)", q_count)
        except Exception as exc:
            log.warning("json_sector_classifier: could not load queries.json: %s", exc)
    else:
        log.warning("json_sector_classifier: queries.json not found at %s", queries_path)

    log.info("json_sector_classifier: encoding %d sector descriptions...", n)
    matrix: np.ndarray = model.encode(
        descriptions,
        convert_to_tensor=False,
        normalize_embeddings=True,
        convert_to_numpy=True,
        batch_size=64,
        show_progress_bar=False,
    )
    matrix = matrix.astype(np.float32)
    log.info("json_sector_classifier: sector matrix shape=%s threshold=%.3f ready.",
             matrix.shape, threshold)

    return JsonSectorClassifier(
        model=model, sectors=sectors, sector_matrix=matrix, threshold=threshold
    )
