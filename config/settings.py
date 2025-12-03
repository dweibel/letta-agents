"""Configuration settings for Letta agents."""
import os
from dotenv import load_dotenv

load_dotenv()


class Settings:
    """Central configuration for Letta agent environment."""

    # Letta Server
    LETTA_SERVER_URL: str = os.getenv("LETTA_SERVER_URL", "http://localhost:8283")
    
    # API Keys
    OPENAI_API_KEY: str = os.getenv("OPENAI_API_KEY", "")
    TAVILY_API_KEY: str = os.getenv("TAVILY_API_KEY", "")
    E2B_API_KEY: str = os.getenv("E2B_API_KEY", "")
    
    # Default Models
    DEFAULT_MODEL: str = "openai/gpt-4o-mini"
    DEFAULT_EMBEDDING: str = "openai/text-embedding-3-small"
    
    # Agent IDs (loaded from environment)
    AGENT_PRODUCT_DESIGN: str = os.getenv("AGENT_PRODUCT_DESIGN", "")
    
    # Default Tools
    DEFAULT_TOOLS: list = ["web_search", "run_code"]
    
    @classmethod
    def validate(cls):
        """Validate that required settings are configured."""
        if not cls.OPENAI_API_KEY:
            raise ValueError("OPENAI_API_KEY environment variable is not set")
        if not cls.LETTA_SERVER_URL:
            raise ValueError("LETTA_SERVER_URL environment variable is not set")


# Initialize and validate settings
settings = Settings()

# Validate configuration on import - raises ValueError if invalid
try:
    settings.validate()
except ValueError as e:
    import warnings
    warnings.warn(f"Configuration warning: {e}", RuntimeWarning)
