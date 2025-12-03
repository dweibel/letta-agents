"""Script to create new Letta agents."""
import sys
from agents.agent_manager import AgentManager
from memory.memory_templates import MemoryTemplates
from utils.logger import get_logger

logger = get_logger(__name__)


def create_product_design_agent():
    """Create a product design agent."""
    manager = AgentManager()
    
    agent = manager.create_agent(
        name="Product Design Consultant",
        description="Specializes in product design feedback and UX improvements",
        memory_blocks=MemoryTemplates.create_product_design_agent_memory(),
    )
    
    logger.info(f"Created product design agent: {agent.get_agent_id()}")
    return agent


def create_customer_support_agent():
    """Create a customer support agent."""
    manager = AgentManager()
    
    agent = manager.create_agent(
        name="Customer Support Agent",
        description="Provides customer support and resolves issues",
        memory_blocks=MemoryTemplates.create_customer_support_agent_memory(),
    )
    
    logger.info(f"Created customer support agent: {agent.get_agent_id()}")
    return agent


def create_research_agent():
    """Create a research agent."""
    manager = AgentManager()
    
    agent = manager.create_agent(
        name="Research Assistant",
        description="Assists with research and data analysis",
        memory_blocks=MemoryTemplates.create_research_agent_memory(),
        tools=["web_search", "run_code"],
    )
    
    logger.info(f"Created research agent: {agent.get_agent_id()}")
    return agent


if __name__ == "__main__":
    if len(sys.argv) > 1:
        agent_type = sys.argv[1].lower()
        if agent_type == "design":
            create_product_design_agent()
        elif agent_type == "support":
            create_customer_support_agent()
        elif agent_type == "research":
            create_research_agent()
        else:
            logger.error(f"Unknown agent type: {agent_type}")
            sys.exit(1)
    else:
        logger.info("Creating all agents...")
        create_product_design_agent()
        create_customer_support_agent()
        create_research_agent()
