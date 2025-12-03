"""Agent manager for creating, retrieving, and managing agents."""
from typing import Optional, List, Dict, Any
from letta_client import Letta
from config.settings import settings
from .base_agent import BaseAgent


class AgentManager:
    """Manages creation, retrieval, and lifecycle of Letta agents."""

    def __init__(self):
        """Initialize the agent manager."""
        self.client = Letta(base_url=settings.LETTA_SERVER_URL)

    def create_agent(
        self,
        name: str,
        description: str,
        memory_blocks: List[Dict[str, Any]],
        tools: Optional[List[str]] = None,
        model: Optional[str] = None,
        embedding: Optional[str] = None,
    ) -> BaseAgent:
        """
        Create a new agent.

        Args:
            name: Agent name
            description: Agent description
            memory_blocks: List of memory block dictionaries
            tools: List of tool names
            model: Model to use
            embedding: Embedding model

        Returns:
            BaseAgent: The created agent
        """
        return BaseAgent.create(
            name=name,
            description=description,
            memory_blocks=memory_blocks,
            tools=tools,
            model=model,
            embedding=embedding,
        )

    def get_agent(self, agent_id: str) -> BaseAgent:
        """
        Get an agent by ID.

        Args:
            agent_id: The agent's unique identifier

        Returns:
            BaseAgent: The agent instance
        """
        return BaseAgent(agent_id)

    def list_agents(self) -> List[Dict[str, Any]]:
        """
        List all agents.

        Returns:
            List of agent information dictionaries
        """
        agents = self.client.agents.list()
        return [
            {
                "id": agent.id,
                "name": agent.name,
                "description": agent.description,
                "model": agent.model,
            }
            for agent in agents
        ]

    def delete_agent(self, agent_id: str) -> bool:
        """
        Delete an agent.

        Args:
            agent_id: The agent's unique identifier

        Returns:
            bool: True if successful
        """
        self.client.agents.delete(agent_id)
        return True

    def get_agent_messages(self, agent_id: str) -> List[Dict[str, Any]]:
        """
        Get conversation history for an agent.

        Note: Agent conversation history is stored server-side in Letta.
        This method retrieves the agent object with its metadata. For accessing
        conversation messages, send_message returns the full response including
        message history.

        Args:
            agent_id: The agent's unique identifier

        Returns:
            List of message dictionaries from agent's conversation history

        Warning:
            Conversation history retrieval depends on Letta server capabilities.
            Currently, messages are accessible through direct API calls to the
            Letta server. Use send_message() for standard interactions.
        """
        # Future enhancement: Implement once Letta API provides message history endpoint
        agent = self.client.agents.get(agent_id)
        if agent:
            return {
                "agent_id": agent.id,
                "messages_available": "Use BaseAgent.send_message() for interactions"
            }
        return []
