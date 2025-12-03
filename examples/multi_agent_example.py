"""Example of multi-agent interaction."""
from agents.agent_manager import AgentManager
from utils.logger import get_logger

logger = get_logger(__name__)


def main():
    """Demonstrate multi-agent capabilities and patterns.
    
    Current capabilities:
    - List and discover multiple agents
    - Load individual agents independently
    - Each agent maintains its own state and conversation history
    
    Future enhancements:
    - Cross-agent communication using send_message_to_agent_async
    - Shared memory blocks between agents
    - Multi-agent workflows and orchestration
    - See: https://docs.letta.com/features/multi-agent-systems
    """
    manager = AgentManager()
    
    try:
        # Get or create multiple agents
        logger.info("Setting up multiple agents...")
        
        # List existing agents
        agents = manager.list_agents()
        logger.info(f"Available agents: {len(agents)}")
        for agent in agents:
            logger.info(f"  - {agent['name']}: {agent['id']}")
        
        if not agents:
            logger.warning("No agents found. Create agents using:")
            logger.warning("  uv run python scripts/create_agents.py")
            return
        
        # Example: Load and use individual agents
        if len(agents) > 0:
            first_agent_id = agents[0]['id']
            logger.info(f"\nLoading first agent: {first_agent_id}")
            agent = manager.get_agent(first_agent_id)
            logger.info(f"Successfully loaded: {agent.get_agent_info()}")
        
        # Multi-agent patterns in development:
        # 1. Agent-to-agent messaging (via Letta's send_message_to_agent_async tool)
        # 2. Shared memory blocks for collaborative context
        # 3. Workflow orchestration with tool rules
        # See AGENTS.md for advanced patterns documentation
        
    except Exception as e:
        logger.error(f"Error in multi-agent example: {e}")


if __name__ == "__main__":
    main()
