"""Example of streaming responses from a Letta agent."""
from agents.implementations.agent_12093926_0f0f_4776_b6b0_6c11721a1b07 import (
    ProductDesignAgent,
)
from utils.logger import get_logger

logger = get_logger(__name__)


def main():
    """Stream a response from the product design agent."""
    try:
        logger.info("Initializing Product Design Agent...")
        agent = ProductDesignAgent()
        
        message = "Provide a detailed analysis of modern mobile app design trends"
        logger.info(f"Streaming response for: {message}")
        
        print("Agent response (streaming):")
        print("-" * 50)
        
        for chunk in agent.stream_message(message):
            print(chunk, end="", flush=True)
        
        print("\n" + "-" * 50)
        logger.info("Stream complete")
    except Exception as e:
        logger.error(f"Error running streaming example: {e}")
        logger.info("Ensure LETTA_SERVER_URL is configured and server is running.")
        logger.info("Set AGENT_PRODUCT_DESIGN env var with an existing agent ID, or create one using:")
        logger.info("  uv run python scripts/create_agents.py design")


if __name__ == "__main__":
    main()
