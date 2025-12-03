"""Pytest configuration and fixtures for letta-agents tests."""
import pytest
import os
from unittest.mock import MagicMock, patch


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
