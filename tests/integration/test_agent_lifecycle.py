"""Example integration tests interacting with a local Letta server.

These tests are marked as `integration` and demonstrate proper
creation and cleanup of test artifacts. All created names/IDs are
prefixed with `test` so the session teardown fixture can remove them.
"""
from __future__ import annotations

import pytest


@pytest.mark.integration
def test_create_agent_and_send_message(test_agent_factory, letta_client):
    """Create a test agent, send a message to it, and assert a response.

    This is a simple smoke/integration test to verify connectivity
    to the local Letta server and basic agent lifecycle.
    """
    # Create an agent with a deterministic suffix for easier debugging
    agent = test_agent_factory(name_suffix="lifecycle")

    # Agent should have either an id or a name that reflects our 'test' prefix
    agent_id = getattr(agent, "id", None) or (agent.get("id") if isinstance(agent, dict) else None)
    agent_name = getattr(agent, "name", None) or (agent.get("name") if isinstance(agent, dict) else None)

    assert agent_id or agent_name, "Agent creation did not return an id or name"
    assert (agent_id and str(agent_id).startswith("test")) or (isinstance(agent_name, str) and agent_name.startswith("test-agent-")), "Created agent must be test-prefixed"

    # Send a single user message (Letta agents are stateful; send only one message)
    # The SDK returns a response object with a `.messages` iterable
    response = letta_client.agents.messages.create(agent_id, messages=[{"role": "user", "content": "Hello from integration test"}])

    # Basic assertion: there should be at least one message with non-empty content
    messages = getattr(response, "messages", None) or (response.get("messages") if isinstance(response, dict) else None) or []
    assert messages, "Expected at least one message in response"

    has_content = False
    for msg in messages:
        content = getattr(msg, "content", None) or (msg.get("content") if isinstance(msg, dict) else None)
        if content:
            has_content = True
            break

    assert has_content, "Expected at least one message with content in the response"
