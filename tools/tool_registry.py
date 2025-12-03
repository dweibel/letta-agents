"""Tool registry for managing custom Letta tools."""
from typing import Callable, Dict
from letta_client import Letta
from config.settings import settings


class ToolRegistry:
    """Registry for managing and registering custom tools."""

    def __init__(self):
        """Initialize the tool registry."""
        self.client = Letta(base_url=settings.LETTA_SERVER_URL)
        self.tools: Dict[str, Callable] = {}

    def register_tool(self, name: str, func: Callable) -> None:
        """
        Register a custom tool.

        Args:
            name: Tool name
            func: Callable tool function
        """
        self.tools[name] = func

    def create_tool_in_letta(self, func: Callable) -> Dict:
        """
        Create a tool in Letta from a Python function.

        Args:
            func: The Python function to convert to a Letta tool

        Returns:
            Dict: Tool information from Letta
        """
        tool = self.client.tools.create_from_function(func=func)
        return {
            "name": tool.name,
            "description": tool.description,
            "id": tool.id,
        }

    def list_tools(self) -> Dict[str, Callable]:
        """Get all registered tools."""
        return self.tools.copy()

    def get_tool(self, name: str) -> Callable:
        """Get a specific tool by name."""
        return self.tools.get(name)
