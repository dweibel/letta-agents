# Config Module

Configuration management for Letta agents.

## Files

- **`settings.py`** - Central configuration class with environment variable loading

## Usage

```python
from config.settings import settings

print(settings.LETTA_SERVER_URL)
print(settings.DEFAULT_MODEL)

# Configuration is automatically validated on import
# Raises ValueError if required settings are missing
```

## Configuration

All settings are loaded from environment variables defined in `.env`:

- `LETTA_SERVER_URL` - Letta server URL (default: http://localhost:8283)
- `OPENAI_API_KEY` - OpenAI API key (**required**)
- `TAVILY_API_KEY` - Tavily API key (optional)
- `E2B_API_KEY` - E2B API key (optional)
- `AGENT_PRODUCT_DESIGN` - Product design agent ID (optional)

See `.env.example` for a template with all configuration options.

## Validation

Settings are automatically validated when the module is imported. If required settings are missing, a warning is issued (or an exception if you call `settings.validate()` directly).
