# Tools Module

Custom tools and tool registry for Letta agents.

## Files

- **`custom_tools.py`** - Custom tool implementations with real-world examples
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

### Real-World Examples

The project includes practical tool examples in `custom_tools.py`:

- **`search_product_database(query, category)`** - Search products by query and category
- **`get_user_preferences(user_id)`** - Retrieve user personalization data
- **`update_order_status(order_id, status)`** - Modify order state in system

## Built-in Tools

Letta supports these built-in tools:

- `web_search` - Search the web (requires `TAVILY_API_KEY`)
- `run_code` - Execute code in a sandbox (requires `E2B_API_KEY`)

## Using Tools with Agents

### With Built-in Tools

```python
# Create agent with built-in tools
agent = manager.create_agent(
    name="Research Agent",
    description="Researches topics and analyzes data",
    memory_blocks=memory_blocks,
    tools=["web_search", "run_code"],  # Built-in tools
)

# Agent will call these tools automatically when needed
response = agent.send_message("Search for Python best practices and create a summary")
```

### With Custom Tools

```python
from tools.tool_registry import ToolRegistry
from tools.custom_tools import search_product_database, get_user_preferences

# Create and register custom tools
registry = ToolRegistry()
registry.create_tool_in_letta(search_product_database)
registry.create_tool_in_letta(get_user_preferences)

# Create agent with custom tools
agent = manager.create_agent(
    name="E-commerce Support Agent",
    description="Helps customers find products",
    memory_blocks=memory_blocks,
    tools=["search_product_database", "get_user_preferences"],  # Custom tools
)

# Agent calls tools during conversation
response = agent.send_message("Find me gaming laptops")
```

### Tool Execution Flow

When an agent needs to use a tool:

1. **Agent analyzes** the user message
2. **Agent calls tool** with appropriate arguments (executed server-side in Letta)
3. **Tool returns result** to the agent
4. **Agent processes** the result and responds to user

Tools are executed server-side by Letta, not in your Python code.

## Tool Requirements

- All tool functions must have **type hints** for all parameters
- All tool functions must return a **string** value
- All tool functions must have a **docstring** explaining purpose, args, and returns
- Tool names must be **alphanumeric and underscores only**

## Troubleshooting

**Tool not found**: Ensure the tool is registered and included in agent creation:
```python
tools=["search_product_database"]  # Use tool name, not function reference
```

**Tool argument errors**: Verify function signature matches what agent passes.

**Tool execution fails**: Check agent response for tool_call messages to see error details.
