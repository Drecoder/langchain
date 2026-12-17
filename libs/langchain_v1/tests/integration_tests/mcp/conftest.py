"""Test configuration for the MCP integration tests."""

from importlib.metadata import version

_MCP_MIN_PYDANTIC = (2, 12)
"""`mcp` and `mcp-types` require pydantic 2.12, well above this package's floor."""

if tuple(int(part) for part in version("pydantic").split(".")[:2]) < _MCP_MIN_PYDANTIC:
    # The pydantic compatibility run pins an older pydantic after resolution.
    # Skip this directory there, as tests/unit_tests/mcp/conftest.py does.
    collect_ignore_glob = ["*.py"]
