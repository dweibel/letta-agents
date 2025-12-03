# Tests Module

Unit test suite for letta-agents project using pytest.

## Files

- **`conftest.py`** - Pytest configuration and shared fixtures
- **`test_agents.py`** - Tests for BaseAgent and AgentManager
- **`test_memory.py`** - Tests for MemoryTemplates
- **`test_utils.py`** - Tests for ResponseParser and Logger
- **`test_config.py`** - Tests for Settings configuration

## Quick Start

```bash
# Run all tests
uv run pytest

# Run with coverage
uv run pytest --cov=. --cov-report=term-missing

# Run specific test file
uv run pytest tests/test_agents.py -v
```

## Test Coverage

- **agents/** - BaseAgent, AgentManager
- **memory/** - MemoryTemplates (all template types)
- **utils/** - ResponseParser, Logger
- **config/** - Settings and validation

## Key Fixtures

Available fixtures in `conftest.py`:

- `mock_letta_client` - Mocked Letta API client
- `sample_agent_id` - Test agent ID
- `sample_memory_blocks` - Sample memory configuration
- `mock_settings` - Configured test settings
- `sample_response_messages` - Mock agent responses

See [TESTING.md](../TESTING.md) for comprehensive testing documentation.
