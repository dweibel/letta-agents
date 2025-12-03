"""Example of multi-agent interaction."""
from agents.agent_manager import AgentManager
from memory.memory_templates import MemoryTemplates
from utils.logger import get_logger

logger = get_logger(__name__)


def main():
    """Demonstrate multi-agent interaction."""
    manager = AgentManager()
    
    # Get or create multiple agents
    logger.info("Setting up multiple agents...")
    
    # List existing agents
    agents = manager.list_agents()
    logger.info(f"Available agents: {len(agents)}")
    for agent in agents:
        logger.info(f"  - {agent['name']}: {agent['id']}")
    
    # You can use send_message_to_agent_async for cross-agent communication
    # This is a placeholder for advanced multi-agent patterns
    # See Letta documentation for detailed implementation


if __name__ == "__main__":
    main()
