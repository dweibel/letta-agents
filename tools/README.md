# Tools Module

Custom tools and tool registry for Letta agents.

## Files

- **`custom_tools.py`** - Custom tool implementations
- **`tool_registry.py`** - Registry for managing and registering tools

## ToolRegistry

Manage and register custom tools.

```python
from tools.tool_registry import ToolRegistry
from tools.custom_tools import my_custom_tool

registry = ToolRegistry()

# Register a custom tool
registry.register_tool("search", my_custom_tool)

# Create tool in Letta
tool_info = registry.create_tool_in_letta(my_custom_tool)

# Get tool
tool = registry.get_tool("search")

# List all tools
tools = registry.list_tools()
```

## Custom Tools

Define custom tools as Python functions with type hints and docstrings:

```python
def my_search_tool(query: str) -> str:
    """
    Search for information on a topic.
    
    Args:
        query (str): The search query
    
    Returns:
        str: Search results
    """
    # Implementation here
    return f"Results for: {query}"
```

## Built-in Tools

Letta supports these built-in tools:

- `web_search` - Search the web (requires `TAVILY_API_KEY`)
- `run_code` - Execute code in a sandbox (requires `E2B_API_KEY`)

## Using Tools with Agents

```python
# Create agent with tools
agent = manager.create_agent(
    name="Research Agent",
    description="Researches topics",
    memory_blocks=memory_blocks,
    tools=["web_search", "run_code"],  # Built-in tools
)

# Agent will call these tools automatically when needed
response = agent.send_message("Search for Python best practices")
```
