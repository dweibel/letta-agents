# Testing Guide

This project uses pytest for unit testing with comprehensive coverage across all modules.

## Running Tests

### Run all tests
```bash
uv run pytest
```

### Run tests with coverage report
```bash
uv run pytest --cov=. --cov-report=term-missing
```

### Run specific test file
```bash
uv run pytest tests/test_agents.py
```

### Run specific test class
```bash
uv run pytest tests/test_agents.py::TestBaseAgent
```

### Run specific test function
```bash
uv run pytest tests/test_agents.py::TestBaseAgent::test_init_with_agent_id
```

### Run tests in verbose mode
```bash
uv run pytest -v
```

### Run tests matching a pattern
```bash
uv run pytest -k "agent" -v
```

## Test Structure

```
tests/
├── __init__.py           # Test package marker
├── conftest.py           # Shared fixtures and configuration
├── test_agents.py        # Tests for agents module
├── test_memory.py        # Tests for memory module
├── test_utils.py         # Tests for utils module
└── test_config.py        # Tests for config module
```

## Test Files

### `test_agents.py`
Tests for `BaseAgent` and `AgentManager` classes:
- Agent initialization
- Message sending (single and streaming)
- Agent information retrieval
- Agent listing and management

### `test_memory.py`
Tests for `MemoryTemplates` class:
- Creating human, persona, and custom memory blocks
- Memory block structure validation
- Pre-configured agent memory templates

### `test_utils.py`
Tests for utilities:
- `ResponseParser` - Extracting different message types
- `Logger` - Logger creation and configuration

### `test_config.py`
Tests for configuration:
- Settings loading from environment
- Default values
- Configuration validation

## Fixtures (conftest.py)

Reusable test fixtures:

- `mock_letta_client` - Mocked Letta client
- `sample_agent_id` - Sample agent ID
- `sample_memory_blocks` - Sample memory block data
- `mock_settings` - Mocked settings with environment setup
- `sample_response_messages` - Sample agent response messages

Usage in tests:
```python
def test_something(mock_letta_client, sample_agent_id):
    """Test using fixtures."""
    # mock_letta_client and sample_agent_id are automatically injected
    pass
```

## Coverage

View coverage report:
```bash
uv run pytest --cov=. --cov-report=html
```

This generates an HTML coverage report in `htmlcov/index.html`.

## Best Practices

1. **Use descriptive names** - Test function names should describe what they test
2. **One assertion per test** (when possible) - Makes failures clear
3. **Use fixtures** - Avoid duplicating setup code
4. **Mock external dependencies** - Don't rely on external services
5. **Test edge cases** - Empty lists, None values, errors
6. **Keep tests fast** - Mock slow operations

## Adding New Tests

1. Create a test file: `tests/test_module_name.py`
2. Import pytest and the module to test
3. Create test classes for organization
4. Write test functions starting with `test_`
5. Use fixtures from `conftest.py` when appropriate

Example:
```python
"""Tests for my_module."""
import pytest
from my_module import MyClass


class TestMyClass:
    """Tests for MyClass."""

    def test_feature(self, mock_setting):
        """Test specific feature."""
        obj = MyClass()
        result = obj.do_something()
        assert result == expected_value
```

## Continuous Integration

Tests can be run in CI/CD pipelines:

```bash
# Full test suite with coverage
uv run pytest --cov=. --cov-report=xml

# Lint and test
uv run pylint $(find . -name '*.py')
uv run pytest
```

## Troubleshooting

### Import errors
Ensure you're running tests with `uv run pytest` to use the project environment.

### Fixture not found
Check that fixtures are defined in `conftest.py` or in the test file itself.

### Mock not working
Verify you're patching at the right location - where the object is imported, not where it's defined.

## Resources

- [pytest documentation](https://docs.pytest.org/)
- [unittest.mock documentation](https://docs.python.org/3/library/unittest.mock.html)
- [pytest-cov documentation](https://pytest-cov.readthedocs.io/)

## Integration tests (local Letta server)

These project includes example integration tests that talk to a locally
running Letta server. By design the tests create artifacts prefixed with
`test` and a session teardown fixture removes those artifacts so the
server is left in the same state it was found in.

Environment:
- `LETTA_SERVER_URL` or `LETTA_BASE_URL` — URL for local server (default: `http://localhost:8283`).
- `LETTA_API_KEY` — optional token if your local server is protected.

Run integration tests only when the local Letta server is running:

```bash
# Run only integration tests
uv run pytest -m integration -q

# Run integration tests with coverage
uv run pytest -m integration --cov=. --cov-report=term-missing
```

Notes:
- Tests create artifacts with names/IDs starting with `test` so the
    session fixture can safely delete them at teardown.
- Avoid modifying existing production agents in integration tests —
    prefer creating test agents with the provided `test_agent_factory`.
