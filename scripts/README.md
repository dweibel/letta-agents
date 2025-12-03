# Scripts Module

Command-line scripts for agent management.

## Scripts

### create_agents.py

Create new agents.

```bash
# Create all agents
python scripts/create_agents.py

# Create specific agent type
python scripts/create_agents.py design
python scripts/create_agents.py support
python scripts/create_agents.py research
```

Available agent types:
- `design` - Product design agent
- `support` - Customer support agent
- `research` - Research assistant agent

### list_agents.py

List all existing agents.

```bash
python scripts/list_agents.py
```

Output:
```
Found N agent(s):
  - Agent Name (ID: agent-id-here)
    Description: Agent description
    Model: openai/gpt-4o-mini
```

### delete_agents.py

Delete an agent by ID.

```bash
python scripts/delete_agents.py <agent-id>
```

Example:
```bash
python scripts/delete_agents.py agent-12093926-0f0f-4776-b6b0-6c11721a1b07
```

## Usage from Code

Scripts can also be imported and used directly:

```python
from scripts.create_agents import create_product_design_agent
from scripts.list_agents import list_all_agents

# Create agent
agent = create_product_design_agent()

# List agents
list_all_agents()
```

## Running with UV

Use `uv run` to execute scripts in the project environment:

```bash
uv run python scripts/create_agents.py design
uv run python scripts/list_agents.py
uv run python examples/simple_chat.py
```

Or run with development dependencies:

```bash
uv run --all-extras python scripts/create_agents.py
```
