"""Base agent class with common functionality."""
from typing import Optional, List, Dict, Any
from letta_client import Letta
from config.settings import settings


class BaseAgent:
    """Base class for Letta agents with common operations."""

    def __init__(self, agent_id: str):
        """
        Initialize agent with existing agent ID.

        Args:
            agent_id: The unique identifier of the agent
        """
        self.agent_id = agent_id
        self.client = Letta(base_url=settings.LETTA_SERVER_URL)
        self.agent = self.client.agents.get(agent_id)

    @classmethod
    def create(
        cls,
        name: str,
        description: str,
        memory_blocks: List[Dict[str, Any]],
        tools: Optional[List[str]] = None,
        model: Optional[str] = None,
        embedding: Optional[str] = None,
    ):
        """
        Create a new agent.

        Args:
            name: Agent name
            description: Agent description
            memory_blocks: List of memory block dictionaries
            tools: List of tool names (defaults to DEFAULT_TOOLS)
            model: Model to use (defaults to DEFAULT_MODEL)
            embedding: Embedding model (defaults to DEFAULT_EMBEDDING)

        Returns:
            BaseAgent: Instance of the created agent
        """
        client = Letta(base_url=settings.LETTA_SERVER_URL)
        
        if tools is None:
            tools = settings.DEFAULT_TOOLS
        if model is None:
            model = settings.DEFAULT_MODEL
        if embedding is None:
            embedding = settings.DEFAULT_EMBEDDING

        agent = client.agents.create(
            name=name,
            description=description,
            memory_blocks=memory_blocks,
            tools=tools,
            model=model,
            embedding=embedding,
        )

        return cls(agent.id)

    def send_message(self, content: str) -> str:
        """
        Send a single message to the agent and get response.

        Args:
            content: The user message content

        Returns:
            str: The agent's response content
        """
        response = self.client.agents.messages.create(
            agent_id=self.agent_id,
            messages=[{"role": "user", "content": content}],
        )

        # Extract assistant message
        for msg in response.messages:
            if msg.message_type == "assistant_message":
                return msg.content

        return ""

    def stream_message(self, content: str):
        """
        Send a message and stream the response.

        Args:
            content: The user message content

        Yields:
            str: Streamed response content
        """
        stream = self.client.agents.messages.create(
            agent_id=self.agent_id,
            messages=[{"role": "user", "content": content}],
            streaming=True,
            stream_tokens=True,
        )

        for chunk in stream:
            if chunk.message_type == "assistant_message" and chunk.content:
                yield chunk.content

    def get_agent_id(self) -> str:
        """Get the agent's unique identifier."""
        return self.agent_id

    def get_agent_info(self) -> Dict[str, Any]:
        """Get detailed agent information."""
        return {
            "id": self.agent.id,
            "name": self.agent.name,
            "description": self.agent.description,
            "model": self.agent.model,
        }
