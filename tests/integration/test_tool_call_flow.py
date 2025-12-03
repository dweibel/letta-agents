"""Integration test: create a tool, attach it to an agent, and invoke it."""
from __future__ import annotations

import json
import pytest


@pytest.mark.integration
def test_agent_invokes_tool(letta_client):
    from tests.integration.helpers import create_tool_agent_and_invoke

    # Define a top-level function for the tool
    def test_invokable_tool(query: str) -> str:
        """Echo tool used for invocation test.

        Args:
            query: the text to echo

        Returns:
            echoed text
        """
        return f"invoked:{query}"

    data = create_tool_agent_and_invoke(letta_client, test_invokable_tool, "hello-tool")
    tool_info = data["tool"]
    agent_id = data["agent_id"]
    response = data["response"]
    messages = data["messages"]

    # Inspect returned messages for a tool_call and tool_return
    messages = getattr(response, "messages", None) or (response.get("messages") if isinstance(response, dict) else [])

    saw_tool_call = False
    saw_tool_return = False
    saw_expected_return = False
    for m in messages:
        mtype = getattr(m, "message_type", None) or (m.get("message_type") if isinstance(m, dict) else None)
        if mtype == "tool_call_message":
            saw_tool_call = True
        if mtype == "tool_return_message":
            saw_tool_return = True
            # Extract tool return content defensively (SDK may return simple string or object)
            tr = getattr(m, "tool_return", None) or (m.get("tool_return") if isinstance(m, dict) else None)
            if tr:
                if isinstance(tr, str):
                    val = tr
                else:
                    # try common attribute names
                    val = getattr(tr, "value", None) or getattr(tr, "output", None) or str(tr)
                if "invoked:" in val:
                    saw_expected_return = True

    assert saw_tool_call, "Expected a tool_call_message in agent response"
    assert saw_tool_return, "Expected a tool_return_message in agent response"
    assert saw_expected_return, "Expected the tool return to contain 'invoked:hello-tool'"
