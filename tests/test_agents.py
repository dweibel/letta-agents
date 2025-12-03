"""Unit tests for agents module."""
import pytest
from unittest.mock import MagicMock, patch
from agents.base_agent import BaseAgent
from agents.agent_manager import AgentManager


class TestBaseAgent:
    """Tests for BaseAgent class."""

    def test_init_with_agent_id(self, mock_letta_client, sample_agent_id):
        """Test BaseAgent initialization with valid agent ID."""
        mock_agent = MagicMock()
        mock_letta_client.agents.get.return_value = mock_agent

        with patch("agents.base_agent.Letta", return_value=mock_letta_client):
            agent = BaseAgent(sample_agent_id)
            assert agent.agent_id == sample_agent_id
            assert agent.agent == mock_agent

    def test_get_agent_id(self, mock_letta_client, sample_agent_id):
        """Test get_agent_id method."""
        mock_agent = MagicMock()
        mock_letta_client.agents.get.return_value = mock_agent

        with patch("agents.base_agent.Letta", return_value=mock_letta_client):
            agent = BaseAgent(sample_agent_id)
            assert agent.get_agent_id() == sample_agent_id

    def test_get_agent_info(self, mock_letta_client, sample_agent_id):
        """Test get_agent_info method."""
        mock_agent = MagicMock()
        mock_agent.id = sample_agent_id
        mock_agent.name = "Test Agent"
        mock_agent.description = "A test agent"
        mock_agent.model = "openai/gpt-4o-mini"
        mock_letta_client.agents.get.return_value = mock_agent

        with patch("agents.base_agent.Letta", return_value=mock_letta_client):
            agent = BaseAgent(sample_agent_id)
            info = agent.get_agent_info()

            assert info["id"] == sample_agent_id
            assert info["name"] == "Test Agent"
            assert info["description"] == "A test agent"
            assert info["model"] == "openai/gpt-4o-mini"

    def test_send_message(self, mock_letta_client, sample_agent_id):
        """Test send_message method."""
        mock_agent = MagicMock()
        mock_letta_client.agents.get.return_value = mock_agent

        # Mock response
        mock_response = MagicMock()
        mock_msg = MagicMock()
        mock_msg.message_type = "assistant_message"
        mock_msg.content = "Hello, I'm the assistant!"
        mock_response.messages = [mock_msg]
        mock_letta_client.agents.messages.create.return_value = mock_response

        with patch("agents.base_agent.Letta", return_value=mock_letta_client):
            agent = BaseAgent(sample_agent_id)
            response = agent.send_message("Hello!")

            assert response == "Hello, I'm the assistant!"
            mock_letta_client.agents.messages.create.assert_called_once()

    def test_send_message_no_response(self, mock_letta_client, sample_agent_id):
        """Test send_message when no assistant message is returned."""
        mock_agent = MagicMock()
        mock_letta_client.agents.get.return_value = mock_agent

        mock_response = MagicMock()
        mock_response.messages = []
        mock_letta_client.agents.messages.create.return_value = mock_response

        with patch("agents.base_agent.Letta", return_value=mock_letta_client):
            agent = BaseAgent(sample_agent_id)
            response = agent.send_message("Hello!")

            assert response == ""

    def test_stream_message(self, mock_letta_client, sample_agent_id):
        """Test stream_message method."""
        mock_agent = MagicMock()
        mock_letta_client.agents.get.return_value = mock_agent

        # Mock streaming response
        mock_chunks = []
        for text in ["Hello", " ", "world", "!"]:
            chunk = MagicMock()
            chunk.message_type = "assistant_message"
            chunk.content = text
            mock_chunks.append(chunk)

        mock_letta_client.agents.messages.create.return_value = iter(mock_chunks)

        with patch("agents.base_agent.Letta", return_value=mock_letta_client):
            agent = BaseAgent(sample_agent_id)
            streamed = list(agent.stream_message("Hello!"))

            assert streamed == ["Hello", " ", "world", "!"]

    def test_stream_message_with_multiple_types(self, mock_letta_client, sample_agent_id):
        """Test streaming with mixed message types."""
        mock_agent = MagicMock()
        mock_letta_client.agents.get.return_value = mock_agent

        # Mix of message types
        mock_chunks = []
        
        # Assistant message
        chunk1 = MagicMock()
        chunk1.message_type = "assistant_message"
        chunk1.content = "Hello"
        mock_chunks.append(chunk1)
        
        # Tool call
        chunk2 = MagicMock()
        chunk2.message_type = "tool_call_message"
        chunk2.content = None
        mock_chunks.append(chunk2)
        
        # Another assistant message
        chunk3 = MagicMock()
        chunk3.message_type = "assistant_message"
        chunk3.content = " world"
        mock_chunks.append(chunk3)

        mock_letta_client.agents.messages.create.return_value = iter(mock_chunks)

        with patch("agents.base_agent.Letta", return_value=mock_letta_client):
            agent = BaseAgent(sample_agent_id)
            streamed = list(agent.stream_message("Hi"))

            # Only assistant messages with content should be yielded
            assert "Hello" in streamed
            assert " world" in streamed

    def test_stream_message_empty_content(self, mock_letta_client, sample_agent_id):
        """Test streaming when chunks have no content."""
        mock_agent = MagicMock()
        mock_letta_client.agents.get.return_value = mock_agent

        mock_chunks = []
        chunk1 = MagicMock()
        chunk1.message_type = "assistant_message"
        chunk1.content = None
        mock_chunks.append(chunk1)

        chunk2 = MagicMock()
        chunk2.message_type = "assistant_message"
        chunk2.content = "text"
        mock_chunks.append(chunk2)

        mock_letta_client.agents.messages.create.return_value = iter(mock_chunks)

        with patch("agents.base_agent.Letta", return_value=mock_letta_client):
            agent = BaseAgent(sample_agent_id)
            streamed = list(agent.stream_message("test"))

            # Should only get the non-None content
            assert streamed == ["text"]

    def test_create_agent_classmethod(self, mock_letta_client, sample_memory_blocks):
        """Test BaseAgent.create classmethod."""
        mock_agent = MagicMock()
        mock_agent.id = "new-agent-123"
        mock_letta_client.agents.create.return_value = mock_agent

        with patch("agents.base_agent.Letta", return_value=mock_letta_client):
            agent = BaseAgent.create(
                name="Test Agent",
                description="A test agent",
                memory_blocks=sample_memory_blocks,
            )

            assert isinstance(agent, BaseAgent)
            assert agent.agent_id == "new-agent-123"
            mock_letta_client.agents.create.assert_called_once()

    def test_create_agent_with_custom_tools(self, mock_letta_client, sample_memory_blocks):
        """Test BaseAgent.create with custom tools."""
        mock_agent = MagicMock()
        mock_agent.id = "custom-tools-agent"
        mock_letta_client.agents.create.return_value = mock_agent

        with patch("agents.base_agent.Letta", return_value=mock_letta_client):
            custom_tools = ["web_search"]
            agent = BaseAgent.create(
                name="Search Agent",
                description="Searches the web",
                memory_blocks=sample_memory_blocks,
                tools=custom_tools,
            )

            call_args = mock_letta_client.agents.create.call_args
            assert call_args.kwargs["tools"] == custom_tools


class TestAgentManager:
    """Tests for AgentManager class."""

    def test_list_agents(self, mock_letta_client):
        """Test list_agents method."""
        mock_agent1 = MagicMock()
        mock_agent1.id = "agent-1"
        mock_agent1.name = "Agent 1"
        mock_agent1.description = "First agent"
        mock_agent1.model = "openai/gpt-4o-mini"

        mock_agent2 = MagicMock()
        mock_agent2.id = "agent-2"
        mock_agent2.name = "Agent 2"
        mock_agent2.description = "Second agent"
        mock_agent2.model = "openai/gpt-4o-mini"

        mock_letta_client.agents.list.return_value = [mock_agent1, mock_agent2]

        with patch("agents.agent_manager.Letta", return_value=mock_letta_client):
            manager = AgentManager()
            agents = manager.list_agents()

            assert len(agents) == 2
            assert agents[0]["name"] == "Agent 1"
            assert agents[1]["name"] == "Agent 2"

    def test_list_agents_empty(self, mock_letta_client):
        """Test list_agents when no agents exist."""
        mock_letta_client.agents.list.return_value = []

        with patch("agents.agent_manager.Letta", return_value=mock_letta_client):
            manager = AgentManager()
            agents = manager.list_agents()

            assert agents == []

    def test_get_agent(self, mock_letta_client, sample_agent_id):
        """Test get_agent method."""
        mock_agent = MagicMock()
        mock_letta_client.agents.get.return_value = mock_agent

        with patch("agents.agent_manager.Letta", return_value=mock_letta_client):
            with patch("agents.agent_manager.BaseAgent") as mock_base:
                manager = AgentManager()
                agent = manager.get_agent(sample_agent_id)

                mock_base.assert_called_once_with(sample_agent_id)

    def test_delete_agent(self, mock_letta_client, sample_agent_id):
        """Test delete_agent method."""
        with patch("agents.agent_manager.Letta", return_value=mock_letta_client):
            manager = AgentManager()
            result = manager.delete_agent(sample_agent_id)

            assert result is True
            mock_letta_client.agents.delete.assert_called_once_with(sample_agent_id)

    def test_create_agent_with_defaults(self, mock_letta_client, sample_memory_blocks):
        """Test create_agent uses default model and tools."""
        mock_agent = MagicMock()
        mock_agent.id = "new-agent-id"
        mock_letta_client.agents.create.return_value = mock_agent

        with patch("agents.agent_manager.Letta", return_value=mock_letta_client):
            with patch("agents.agent_manager.BaseAgent") as mock_base:
                manager = AgentManager()
                agent = manager.create_agent(
                    name="Test Agent",
                    description="Test",
                    memory_blocks=sample_memory_blocks,
                )

                # Verify BaseAgent.create was called with defaults
                mock_base.create.assert_called_once()
                call_kwargs = mock_base.create.call_args.kwargs
                assert call_kwargs["name"] == "Test Agent"
                assert call_kwargs["memory_blocks"] == sample_memory_blocks

    def test_create_agent_with_custom_params(self, mock_letta_client, sample_memory_blocks):
        """Test create_agent with custom model and tools."""
        mock_agent = MagicMock()
        mock_agent.id = "custom-agent"
        mock_letta_client.agents.create.return_value = mock_agent

        with patch("agents.agent_manager.Letta", return_value=mock_letta_client):
            with patch("agents.agent_manager.BaseAgent") as mock_base:
                manager = AgentManager()
                manager.create_agent(
                    name="Custom Agent",
                    description="Custom",
                    memory_blocks=sample_memory_blocks,
                    tools=["web_search"],
                    model="gpt-4",
                    embedding="custom-embedding",
                )

                # Verify BaseAgent.create was called with custom params
                call_kwargs = mock_base.create.call_args.kwargs
                assert call_kwargs["tools"] == ["web_search"]
                assert call_kwargs["model"] == "gpt-4"
                assert call_kwargs["embedding"] == "custom-embedding"
