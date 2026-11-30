from __future__ import annotations

from dataclasses import dataclass
from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from app.core.config import Settings


@dataclass
class MCPConfig:
    base_url: str
    token: str
    timeout: float

    @classmethod
    def from_settings(cls, s: "Settings") -> "MCPConfig":
        return cls(
            base_url=s.mcp_base_url,
            token=s.mcp_token,
            timeout=s.mcp_timeout_seconds,
        )
