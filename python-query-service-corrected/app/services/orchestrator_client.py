import httpx
from app.core.config import Settings
from app.schemas.query import QueryAnalysis


class OrchestratorError(Exception):
    """Go orchestrator unreachable or returned an error."""


class OrchestratorClient:
    def __init__(self, client: httpx.AsyncClient, settings: Settings):
        self.client = client
        self.base = settings.go_url.rstrip("/")
        # Legacy route used by /api/v1/query/analyze
        self.url = self.base + settings.go_search_path
        # New internal query route used by /api/v1/search
        self.internal_url = self.base + settings.go_internal_query_path

    # ── legacy (used by existing /api/v1/query/analyze route) ──────────
    async def search(self, analysis: QueryAnalysis):
        last: Exception | None = None
        for _ in range(2):
            try:
                r = await self.client.post(self.url, json=analysis.model_dump())
                r.raise_for_status()
                return r.json()
            except httpx.HTTPStatusError as e:
                raise OrchestratorError(
                    f"Go returned {e.response.status_code}: {e.response.text[:200]}"
                ) from e
            except (httpx.ConnectError, httpx.ReadTimeout) as e:
                last = e
        raise OrchestratorError(f"Go unreachable at {self.url}: {last}")

    # ── new route used by /api/v1/search ───────────────────────────────
    async def search_v2(self, payload: dict) -> dict:
        """POST to Go /internal/query with the full classified payload."""
        last: Exception | None = None
        for _ in range(2):
            try:
                r = await self.client.post(self.internal_url, json=payload)
                r.raise_for_status()
                return r.json()
            except httpx.HTTPStatusError as e:
                raise OrchestratorError(
                    f"Go returned {e.response.status_code}: {e.response.text[:200]}"
                ) from e
            except (httpx.ConnectError, httpx.ReadTimeout) as e:
                last = e
        raise OrchestratorError(
            f"Go unreachable at {self.internal_url}: {last}"
        )

    async def healthy(self) -> bool:
        try:
            r = await self.client.get(self.base + "/health", timeout=3)
            return r.status_code == 200
        except httpx.HTTPError:
            return False
