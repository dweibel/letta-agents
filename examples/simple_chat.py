"""Simple chat example with a Letta agent."""
from agents.implementations.agent_12093926_0f0f_4776_b6b0_6c11721a1b07 import (
    ProductDesignAgent,
)
from utils.logger import get_logger

logger = get_logger(__name__)


def main():
    """Run a simple chat with the product design agent."""
    try:
        logger.info("Initializing Product Design Agent...")
        agent = ProductDesignAgent()
        
        logger.info(f"Agent ID: {agent.get_agent_id()}")
        logger.info(f"Agent Info: {agent.get_agent_info()}")
        
        # Get design feedback
        design_desc = "A mobile app with a sidebar navigation and card-based layout"
        logger.info(f"Asking for feedback on: {design_desc}")
        
        feedback = agent.get_design_feedback(design_desc)
        logger.info(f"Feedback: {feedback}")
        
        # Get improvement suggestions
        current_design = "The current design uses a hamburger menu for navigation"
        logger.info(f"Asking for improvements on: {current_design}")
        
        suggestions = agent.suggest_improvements(current_design)
        logger.info(f"Suggestions: {suggestions}")
    except Exception as e:
        logger.error(f"Error running example: {e}")
        logger.info("Ensure LETTA_SERVER_URL is configured and server is running.")
        logger.info("Set AGENT_PRODUCT_DESIGN env var with an existing agent ID, or create one using:")
        logger.info("  uv run python scripts/create_agents.py design")


if __name__ == "__main__":
    main()

