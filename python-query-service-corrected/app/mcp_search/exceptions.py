class MCPError(Exception):
    """Base exception for all MCP search errors."""


class MCPUnavailable(MCPError):
    """Raised when the MCP service is unreachable or not started."""
