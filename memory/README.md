# Memory Module

Memory block templates for creating consistent agent memory.

## Files

- **`memory_templates.py`** - Reusable memory block templates

## MemoryTemplates Class

Static methods for creating memory blocks:

- `create_human_block()` - Create human/user memory block
- `create_persona_block()` - Create agent persona block
- `create_custom_block()` - Create custom memory block
- `create_product_design_agent_memory()` - Pre-configured memory for design agent
- `create_customer_support_agent_memory()` - Pre-configured memory for support agent
- `create_research_agent_memory()` - Pre-configured memory for research agent

## Usage

```python
from memory.memory_templates import MemoryTemplates

# Create individual blocks
human_block = MemoryTemplates.create_human_block(
    name="John",
    interests="AI and design",
    context="Working on product development"
)

persona_block = MemoryTemplates.create_persona_block(
    name="Assistant",
    role="Product Design Expert",
    personality="friendly and analytical",
    guidelines="Provide constructive feedback"
)

# Create custom block with description
custom_block = MemoryTemplates.create_custom_block(
    label="project_context",
    value="Building a mobile app",
    description="Current project information"
)

# Use pre-configured templates
design_memory = MemoryTemplates.create_product_design_agent_memory()

# Create agent with templates
agent = manager.create_agent(
    name="Designer",
    description="Design consultant",
    memory_blocks=design_memory,
)
```

## Memory Block Types

### Human Block
Stores information about the user/human interacting with the agent.

### Persona Block
Stores information about the agent itself, its role, and personality.

### Custom Blocks
Domain-specific memory for storing additional context. Always include a `description` field for custom blocks to help the agent understand the block's purpose.
