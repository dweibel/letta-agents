# Examples Module

Example scripts demonstrating Letta agent usage patterns.

## Examples

### simple_chat.py

Basic chat interaction with the product design agent.

```bash
python examples/simple_chat.py
```

Demonstrates:
- Initializing an agent
- Getting agent information
- Sending single messages
- Specific agent methods

### streaming_example.py

Stream responses from an agent.

```bash
python examples/streaming_example.py
```

Demonstrates:
- Streaming responses token-by-token
- Handling streamed chunks
- Real-time output

### multi_agent_example.py

Multi-agent interaction patterns.

```bash
python examples/multi_agent_example.py
```

Demonstrates:
- Listing multiple agents
- Agent discovery
- Cross-agent patterns (future enhancement)

## Running Examples

All examples can be run with UV:

```bash
cd letta-agents
uv run python examples/simple_chat.py
uv run python examples/streaming_example.py
uv run python examples/multi_agent_example.py
```

For development with all tools:

```bash
uv sync --all-extras
uv run python examples/simple_chat.py
```

## Creating Your Own Example

1. Create a new Python file in `examples/`
2. Import necessary modules
3. Use the agent classes and managers
4. Add meaningful docstrings and comments

```python
from agents.base_agent import BaseAgent
from utils.logger import get_logger

logger = get_logger(__name__)

def main():
    """Example usage of Letta agents."""
    agent = BaseAgent("agent-id")
    response = agent.send_message("Your message")
    logger.info(f"Response: {response}")

if __name__ == "__main__":
    main()
```
