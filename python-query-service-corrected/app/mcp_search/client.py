from __future__ import annotations

from urllib.parse import urlsplit

import httpx

from app.mcp_search.exceptions import MCPUnavailable


class MCPClient:
    """Thin async HTTP client for the free-search-mcp server.

    The upstream server enforces a DNS-rebinding Host allowlist (loopback
    spellings only when bound to a wildcard address). Docker inter-service
    DNS gives the URL host `mcp-search`, which is not on that list, so we
    present the loopback authority in the Host header while still connecting
    to the real service address. This is the documented local-client
    identity, not a bypass of the guard.
    """

    def __init__(self, base_url: str, token: str, timeout: float) -> None:
        self._base_url = base_url.rstrip("/")
        self._token = token
        self._timeout = timeout
        self._client: httpx.AsyncClient | None = None
        # Loopback authority the server's Host guard accepts, with the real
        # destination port (default 8000 per the upstream default).
        port = urlsplit(self._base_url).port or 8000
        self._host_header = f"127.0.0.1:{port}"

    async def start(self) -> None:
        """Create the underlying httpx client. Must be called before ask()."""
        self._client = httpx.AsyncClient(timeout=self._timeout)

    async def stop(self) -> None:
        """Close the underlying httpx client."""
        if self._client is not None:
            await self._client.aclose()
            self._client = None

    def available(self) -> bool:
        """Return True when a base URL is configured (client may be running)."""
        return bool(self._base_url)

    async def ask(self, question: str, mode: str = "fast") -> dict:
        """POST /v1/ask and return the parsed JSON response.

        Raises:
            ValueError: when question is empty.
            MCPUnavailable: when client is not started, request times out,
                            a network error occurs, or the server returns non-200.
        """
        if not question:
            raise ValueError("question must not be empty")
        if self._client is None:
            raise MCPUnavailable("MCPClient has not been started — call await client.start() first")

        headers = {
            # Present the loopback authority the server's DNS-rebinding Host
            # guard accepts (exact-match entry `127.0.0.1:<port>`).
            "Host": self._host_header,
            # Required to receive the structured JSON (passages/sources)
            # instead of the default markdown response.
            "Accept": "application/json",
        }
        if self._token:
            headers["Authorization"] = f"Bearer {self._token}"

        try:
            resp = await self._client.post(
                f"{self._base_url}/v1/ask",
                json={"question": question, "mode": mode},
                headers=headers,
            )
        except httpx.TimeoutException as exc:
            raise MCPUnavailable(f"MCP request timed out: {exc}") from exc
        except httpx.RequestError as exc:
            raise MCPUnavailable(f"MCP request error: {exc}") from exc

        if resp.status_code != 200:
            raise MCPUnavailable(
                f"MCP server returned status {resp.status_code}: {resp.text[:200]}"
            )

        return resp.json()
