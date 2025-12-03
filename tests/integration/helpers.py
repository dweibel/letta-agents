"""Small reusable helpers for integration tests.

These helpers centralize common flows used by integration tests:
- create a test-prefixed tool from a Python function
- create an agent with that tool attached
- invoke the tool via the agent and return the raw response/messages

Helpers are intentionally defensive about SDK return shapes.
"""
from __future__ import annotations

import json
from typing import Callable


def create_tool_agent_and_invoke(letta_client, tool_func: Callable, query: str):
    """Create a test tool, attach it to an agent, invoke it, and return results.

    Args:
        letta_client: instantiated `letta_client.Letta`
        tool_func: top-level callable to register as a Letta tool
        query: string to pass to the tool

    Returns:
        dict: {"tool": tool_info, "agent_id": agent_id, "response": response, "messages": messages}
    """
    # create tool using the project's ToolRegistry (keeps behavior consistent)
    from tools.tool_registry import ToolRegistry

    registry = ToolRegistry()
    tool_info = registry.create_tool_in_letta(tool_func)

    # create agent that includes the created tool
    agent = letta_client.agents.create(
        name=f"test-agent-toolcall-{tool_info['id'][:8]}",
        memory_blocks=[{"label": "human", "value": "tester"}, {"label": "persona", "value": "tester"}],
        tool_ids=[tool_info["id"]],
        model="openai/gpt-4o-mini",
        embedding="openai/text-embedding-3-small",
    )

    agent_id = getattr(agent, "id", None) or (agent.get("id") if isinstance(agent, dict) else None)

    kwargs_str = json.dumps({"query": query})
    response = letta_client.agents.messages.create(
        agent_id,
        messages=[{"role": "user", "content": "Invoke tool"}],
        assistant_message_tool_name=tool_info["name"],
        assistant_message_tool_kwarg=kwargs_str,
    )

    messages = getattr(response, "messages", None) or (response.get("messages") if isinstance(response, dict) else [])

    return {"tool": tool_info, "agent_id": agent_id, "response": response, "messages": messages}
