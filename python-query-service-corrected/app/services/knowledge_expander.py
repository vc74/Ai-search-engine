"""
knowledge_expander.py
─────────────────────
Persists the normalized query to artifacts/queries.json after a successful
MCP or search response. External LLM dependency removed.

Design constraints
──────────────────
- Atomic writes: read → modify → write to a tmp file → os.replace().
- asyncio.Lock per file so concurrent requests serialize on writes.
- Never raises to the caller — failures are logged and silently skipped.
"""
from __future__ import annotations

import asyncio
import json
import logging
import os
import tempfile
from pathlib import Path
from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from app.services.json_sector_classifier import JsonSectorClassifier

log = logging.getLogger(__name__)

_QUERIES_LOCK = asyncio.Lock()


def _atomic_write(path: Path, data: str) -> None:
    dir_ = path.parent
    fd, tmp = tempfile.mkstemp(dir=str(dir_), suffix=".tmp")
    try:
        with os.fdopen(fd, "w", encoding="utf-8") as fh:
            fh.write(data)
        os.replace(tmp, path)
    except Exception:
        try:
            os.unlink(tmp)
        except OSError:
            pass
        raise


async def append_query(queries_path: Path, normalized_query: str) -> bool:
    """Append normalized_query to queries.json if not already present."""
    if not normalized_query or not normalized_query.strip():
        return False
    q = normalized_query.strip().lower()
    async with _QUERIES_LOCK:
        try:
            queries: list[str] = json.loads(queries_path.read_text(encoding="utf-8"))
            existing_lower = {x.strip().lower() for x in queries}
            if q in existing_lower:
                log.debug("knowledge_expander: query already present — skip")
                return False
            queries.append(normalized_query.strip())
            _atomic_write(queries_path, json.dumps(queries, indent=2, ensure_ascii=False))
            log.info("knowledge_expander: appended query (%d total)", len(queries))
            return True
        except Exception as exc:
            log.warning("knowledge_expander: failed to append query: %s", exc)
            return False


class KnowledgeExpander:
    """Persists search queries for future classifier improvement."""

    def __init__(self, sectors_path: Path, queries_path: Path) -> None:
        self._sectors_path = sectors_path
        self._queries_path = queries_path

    async def expand(self, normalized_query: str) -> dict:
        """Append query. Returns {"query_added": bool}. Never raises."""
        result = {"query_added": False}
        result["query_added"] = await append_query(self._queries_path, normalized_query)
        return result
