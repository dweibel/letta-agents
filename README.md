# Letta Agents Project

A Python project for building and managing multiple Letta agents with centralized configuration, memory management, and utility functions.

## Overview

This project provides a structured framework for creating and managing multiple AI agents using [Letta](https://docs.letta.com/), an AI operating system for building stateful agents that can learn and improve over time.

## Project Structure

```
letta-agents/
├── config/              # Configuration and settings
├── agents/              # Agent implementations and management
├── tools/               # Custom tools and tool registry
├── memory/              # Memory block templates
├── utils/               # Logging and response parsing utilities
├── scripts/             # Agent management scripts
└── examples/            # Example usage patterns
```

## Quick Start

### 1. Setup

**Install UV** (if not already installed):
```bash
curl -LsSf https://astral.sh/uv/install.sh | sh
```

**Setup project dependencies**:
```bash
# Sync dependencies
uv sync

# Or for development with linting tools
uv sync --all-extras
```

### Pyenv (recommended)

- **Recommended Python version:** `3.11.9` (managed via `pyenv`).
- If you use `pyenv`, set the shell to the correct version before running tests or scripts:

```bash
pyenv shell 3.11.9
python -m pip install --upgrade pip setuptools wheel
python -m pip install -r requirements.txt  # or use `uv sync` as above
```

This project was developed and tested with Python `3.11.9`; using a different patch/minor version may cause test or dependency differences.


### 2. Create an Agent

```python
from agents.agent_manager import AgentManager
from memory.memory_templates import MemoryTemplates

manager = AgentManager()
agent = manager.create_agent(
    name="My Agent",
    description="Agent description",
    memory_blocks=MemoryTemplates.create_product_design_agent_memory(),
)
print(f"Created agent: {agent.get_agent_id()}")
```

### 3. Chat with an Agent

```python
from agents.implementations.agent_12093926_0f0f_4776_b6b0_6c11721a1b07 import ProductDesignAgent

agent = ProductDesignAgent()
response = agent.send_message("Your message here")
print(response)
```

## Configuration

Edit `.env` to set your Letta server URL and API keys (copy from `.env.example` for template):

```
LETTA_SERVER_URL=http://localhost:8283
OPENAI_API_KEY=sk-...
AGENT_PRODUCT_DESIGN=agent-12093926-0f0f-4776-b6b0-6c11721a1b07
```

**Important**: `OPENAI_API_KEY` is **required**. Get it from https://platform.openai.com/api-keys

## Key Components

### `agents/`
- **`base_agent.py`**: Base class for all agents with core functionality
- **`agent_manager.py`**: Manager for creating, retrieving, and managing agents
- **`implementations/`**: Individual agent implementations

### `memory/`
- **`memory_templates.py`**: Reusable memory block templates for consistency across agents

### `config/`
- **`settings.py`**: Centralized configuration for Letta server, models, and API keys

### `utils/`
- **`logger.py`**: Configured logging utilities
- **`response_parser.py`**: Helpers for parsing agent response messages

### `tools/`
- **`custom_tools.py`**: Custom tool implementations
- **`tool_registry.py`**: Registry for managing and registering tools

### `scripts/`
- **`create_agents.py`**: Script to create new agents
- **`list_agents.py`**: Script to list all agents
- **`delete_agents.py`**: Script to delete agents

### `examples/`
- **`simple_chat.py`**: Basic chat example
- **`streaming_example.py`**: Streaming response example
- **`multi_agent_example.py`**: Multi-agent interaction example

## Usage Examples

### Basic Chat
```python
from agents.base_agent import BaseAgent

agent = BaseAgent("agent-12093926-0f0f-4776-b6b0-6c11721a1b07")
response = agent.send_message("Hello!")
print(response)
```

### Streaming
```python
agent = BaseAgent("agent-id-here")
for chunk in agent.stream_message("Tell me a story"):
    print(chunk, end="", flush=True)
```

### Creating Custom Agents
```python
from agents.base_agent import BaseAgent
from memory.memory_templates import MemoryTemplates

class MyAgent(BaseAgent):
    def __init__(self):
        super().__init__("agent-id-here")
    
    def my_custom_method(self, input_text: str) -> str:
        return self.send_message(input_text)
```

## Managing Agents

### List all agents
```bash
python scripts/list_agents.py
```

### Create a new agent
```bash
python scripts/create_agents.py design
python scripts/create_agents.py support
python scripts/create_agents.py research
```

### Delete an agent
```bash
python scripts/delete_agents.py <agent-id>
```

## Requirements

- Python 3.11+
- [UV package manager](https://github.com/astral-sh/uv)
- Letta server running at `http://localhost:8283`
- **OpenAI API key** (required - get from https://platform.openai.com/api-keys)

## Environment Variables

| Variable | Description | Required |
|----------|-------------|----------|
| `LETTA_SERVER_URL` | URL of Letta server | Yes |
| `OPENAI_API_KEY` | OpenAI API key (required for agents) | **Yes** |
| `TAVILY_API_KEY` | Tavily API key for web search | Optional |
| `E2B_API_KEY` | E2B API key for code execution | Optional |
| `AGENT_PRODUCT_DESIGN` | Existing product design agent ID | Optional |

See `.env.example` for a template with all variables.

Note about validation: the project loads settings on import and will issue a `RuntimeWarning` if required settings are missing. If you prefer an explicit exception, call `settings.validate()` which raises `ValueError` when required variables are not set.

## Architecture

### Stateful Agents
Letta agents are **stateful** - they maintain conversation history server-side. Always send only the new message:

```python
# ✓ CORRECT - Single message
response = agent.send_message("Hello")

# ✗ WRONG - Don't send conversation history
response = agent.send_message(previous_messages + [new_message])
```

### Memory Blocks
Agents have three types of memory blocks:
- **human**: Information about the user
- **persona**: Information about the agent itself
- **custom**: Domain-specific memory blocks

### Response Parsing
Use `ResponseParser` to extract different message types:

```python
from utils.response_parser import ResponseParser

response = agent.client.agents.messages.create(...)
parsed = ResponseParser.extract_all_message_types(response.messages)
print(parsed["assistant_messages"])
print(parsed["tool_calls"])
```

## Development

### Adding a New Agent Type

1. Create a new file in `agents/implementations/`
2. Inherit from `BaseAgent`
3. Add custom methods for your agent's functionality
4. Use memory templates from `memory.memory_templates`

### Adding Custom Tools

1. Define the tool in `tools/custom_tools.py`
2. Register it with `ToolRegistry`
3. Include in agent creation

### Testing

Run the test suite with:

```bash
# All tests
uv run pytest

# With coverage report
uv run pytest --cov=. --cov-report=term-missing

# Specific test file
uv run pytest tests/test_agents.py -v
```

See [TESTING.md](TESTING.md) for detailed testing documentation.

## Documentation

For more information, see:
- [Letta Documentation](https://docs.letta.com/)
- [Letta API Reference](https://docs.letta.com/api-reference/overview)
- [AGENTS.md](AGENTS.md) - Development guidelines for Letta
- [UV_SETUP.md](UV_SETUP.md) - UV package manager setup and usage guide
- [TESTING.md](TESTING.md) - Unit testing guide and best practices