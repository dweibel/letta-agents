# Config Module

Configuration management for Letta agents.

## Files

- **`settings.py`** - Central configuration class with environment variable loading

## Usage

```python
from config.settings import settings

print(settings.LETTA_SERVER_URL)
print(settings.DEFAULT_MODEL)
settings.validate()  # Validate required settings
```

## Configuration

All settings are loaded from environment variables defined in `.env`:

- `LETTA_SERVER_URL` - Letta server URL
- `OPENAI_API_KEY` - OpenAI API key
- `TAVILY_API_KEY` - Tavily API key (optional)
- `E2B_API_KEY` - E2B API key (optional)
- `AGENT_PRODUCT_DESIGN` - Product design agent ID

See `/.env` for more details.
