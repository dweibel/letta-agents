"""Integration test: create a tool via ToolRegistry and verify it's present.

This test creates a tool whose function name is prefixed with `test_` so
the teardown logic will remove it at session end.
"""
from __future__ import annotations

import inspect
import pytest


@pytest.mark.integration
def test_create_tool_and_verify(letta_client):
    from tools.tool_registry import ToolRegistry

    # Define a function whose __name__ starts with 'test' so the created
    # tool name will be test-prefixed (SDK typically uses func.__name__).
    def test_sample_tool(query: str) -> str:  # name intentionally starts with 'test'
        """Echo tool used for integration test.

        Args:
            query: input string

        Returns:
            echoed string
        """
        return f"echo:{query}"

    registry = ToolRegistry()
    tool_info = registry.create_tool_in_letta(test_sample_tool)

    # The registry returns a dict with id/name (see implementation)
    assert isinstance(tool_info, dict)
    assert "id" in tool_info and tool_info["id"], f"Tool create missing id: {tool_info}"
    assert "name" in tool_info and tool_info["name"], f"Tool create missing name: {tool_info}"

    # Tool name should contain the test prefix
    assert tool_info["name"].startswith("test") or tool_info["name"].startswith("test_"), f"Tool name not test-prefixed: {tool_info['name']}"

    # Verify the tool appears in the server-side listing
    found = False
    try:
        items = letta_client.tools.list()
    except Exception:
        items = []

    for it in items:
        tid = getattr(it, "id", None) or (it.get("id") if isinstance(it, dict) else None)
        tname = getattr(it, "name", None) or (it.get("name") if isinstance(it, dict) else None)
        if tid == tool_info["id"] or tname == tool_info["name"]:
            found = True
            break

    assert found, "Created tool not found in server listing"
