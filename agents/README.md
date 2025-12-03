# Agents Module

Core agent implementations and management.

## Files

- **`base_agent.py`** - Base class for all agents with common functionality
- **`agent_manager.py`** - Manager for creating, retrieving, and managing agents
- **`implementations/`** - Individual agent implementations

## Key Classes

### BaseAgent

Base class for creating Letta agents.

```python
from agents.base_agent import BaseAgent

# Create or load an existing agent
agent = BaseAgent("agent-id")

# Send a message
response = agent.send_message("Hello!")

# Stream a message
for chunk in agent.stream_message("Tell me a story"):
    print(chunk, end="", flush=True)
```

### AgentManager

Manager for agent lifecycle operations.

```python
from agents.agent_manager import AgentManager
from memory.memory_templates import MemoryTemplates

manager = AgentManager()

# Create a new agent
agent = manager.create_agent(
    name="My Agent",
    description="Description",
    memory_blocks=MemoryTemplates.create_product_design_agent_memory(),
)

# List all agents
agents = manager.list_agents()

# Get an agent by ID
agent = manager.get_agent("agent-id")

# Delete an agent
manager.delete_agent("agent-id")
```

## Custom Agents

Create custom agents by inheriting from `BaseAgent`:

```python
from agents.base_agent import BaseAgent

class MyCustomAgent(BaseAgent):
    def __init__(self):
        super().__init__("agent-id")
    
    def custom_method(self, input_text: str) -> str:
        """Custom method specific to this agent."""
        return self.send_message(input_text)
```

Place custom agent implementations in `implementations/` directory.
