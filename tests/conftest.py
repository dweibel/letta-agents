"""Pytest configuration and fixtures for letta-agents tests."""
import pytest
import os
from unittest.mock import MagicMock, patch
import json


@pytest.fixture
def tool_agent_factory(letta_client):
    """Factory fixture to create test tool + agent for integration tests.

    This is a convenience for unit tests that run against a live server.
    It records created ids and attempts to delete them at teardown.
    """
    from tools.tool_registry import ToolRegistry

    registry = ToolRegistry()
    created_tool_ids = []
    created_agent_ids = []

    def _create(tool_func, query: str = "hello"):
        tool_info = registry.create_tool_in_letta(tool_func)
        tid = tool_info.get("id")
        if tid:
            created_tool_ids.append(tid)

        agent = letta_client.agents.create(
            name=f"test-agent-toolcall-{tid[:8] if tid else 'auto'}",
            memory_blocks=[{"label": "human", "value": "tester"}, {"label": "persona", "value": "tester"}],
            tool_ids=[tid] if tid else [],
            model="openai/gpt-4o-mini",
            embedding="openai/text-embedding-3-small",
        )
        aid = getattr(agent, "id", None) or (agent.get("id") if isinstance(agent, dict) else None)
        if aid:
            created_agent_ids.append(aid)

        def invoke(q: str = query):
            kwargs_str = json.dumps({"query": q})
            resp = letta_client.agents.messages.create(
                aid,
                messages=[{"role": "user", "content": "Invoke tool"}],
                assistant_message_tool_name=tool_info.get("name"),
                assistant_message_tool_kwarg=kwargs_str,
            )
            messages = getattr(resp, "messages", None) or (resp.get("messages") if isinstance(resp, dict) else [])
            return {"response": resp, "messages": messages}

        return {"tool": tool_info, "agent_id": aid, "invoke": invoke}

    yield _create

    # Teardown
    for aid in created_agent_ids:
        try:
            letta_client.agents.delete(aid)
        except Exception:
            try:
                time.sleep(0.2)
                letta_client.agents.delete(aid)
            except Exception:
                pass

    tools_res = getattr(letta_client, "tools", None)
    for tid in created_tool_ids:
        if tools_res:
            delete_fn = getattr(tools_res, "delete", None)
            if callable(delete_fn):
                try:
                    delete_fn(tid)
                except Exception:
                    try:
                        time.sleep(0.2)
                        delete_fn(tid)
                    except Exception:
                        pass


@pytest.fixture
def mock_letta_client():
    """Mock Letta client for testing."""
    with patch("agents.base_agent.Letta") as mock_client:
        client_instance = MagicMock()
        mock_client.return_value = client_instance
        yield client_instance


@pytest.fixture
def sample_agent_id():
    """Sample agent ID for testing."""
    return "agent-12093926-0f0f-4776-b6b0-6c11721a1b07"


@pytest.fixture
def sample_memory_blocks():
    """Sample memory blocks for testing."""
    return [
        {
            "label": "human",
            "value": "The user's name is John. They like coding.",
        },
        {
            "label": "persona",
            "value": "I am an AI assistant. My personality is friendly and professional.",
        },
    ]


@pytest.fixture
def mock_settings(monkeypatch):
    """Mock settings for testing."""
    monkeypatch.setenv("LETTA_SERVER_URL", "http://localhost:8283")
    monkeypatch.setenv("OPENAI_API_KEY", "test-key")
    
    from config.settings import Settings
    settings = Settings()
    return settings


@pytest.fixture
def sample_response_messages():
    """Sample agent response messages for testing."""
    mock_messages = []
    
    # Assistant message
    assistant_msg = MagicMock()
    assistant_msg.message_type = "assistant_message"
    assistant_msg.content = "This is the assistant's response."
    mock_messages.append(assistant_msg)
    
    # Tool call message
    tool_call_msg = MagicMock()
    tool_call_msg.message_type = "tool_call_message"
    tool_call = MagicMock()
    tool_call.name = "web_search"
    tool_call.arguments = {"query": "test"}
    tool_call_msg.tool_calls = [tool_call]
    mock_messages.append(tool_call_msg)
    
    # Tool return message
    tool_return_msg = MagicMock()
    tool_return_msg.message_type = "tool_return_message"
    tool_return_msg.tool_name = "web_search"
    tool_return_msg.tool_return = "Search results here"
    mock_messages.append(tool_return_msg)
    
    return mock_messages
