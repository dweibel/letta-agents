"""Script to list all Letta agents."""
from agents.agent_manager import AgentManager
from utils.logger import get_logger

logger = get_logger(__name__)


def list_all_agents():
    """List all agents."""
    manager = AgentManager()
    agents = manager.list_agents()
    
    if not agents:
        logger.info("No agents found")
        return
    
    logger.info(f"Found {len(agents)} agent(s):")
    for agent in agents:
        logger.info(f"  - {agent['name']} (ID: {agent['id']})")
        logger.info(f"    Description: {agent['description']}")
        logger.info(f"    Model: {agent['model']}")


if __name__ == "__main__":
    list_all_agents()
