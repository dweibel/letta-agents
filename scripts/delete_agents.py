"""Script to delete Letta agents."""
import sys
from agents.agent_manager import AgentManager
from utils.logger import get_logger

logger = get_logger(__name__)


def delete_agent(agent_id: str):
    """Delete an agent by ID."""
    manager = AgentManager()
    
    try:
        manager.delete_agent(agent_id)
        logger.info(f"Successfully deleted agent: {agent_id}")
    except Exception as e:
        logger.error(f"Failed to delete agent {agent_id}: {e}")
        sys.exit(1)


if __name__ == "__main__":
    if len(sys.argv) < 2:
        logger.error("Usage: python delete_agents.py <agent_id>")
        sys.exit(1)
    
    agent_id = sys.argv[1]
    delete_agent(agent_id)
