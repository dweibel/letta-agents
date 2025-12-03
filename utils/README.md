# Utils Module

Utility functions for logging and response parsing.

## Files

- **`logger.py`** - Logging configuration
- **`response_parser.py`** - Response parsing utilities

## Logger

Get a configured logger instance:

```python
from utils.logger import get_logger

logger = get_logger(__name__)
logger.info("Information message")
logger.warning("Warning message")
logger.error("Error message")
```

## ResponseParser

Parse different message types from agent responses:

```python
from utils.response_parser import ResponseParser

# Get response from agent
response = agent.client.agents.messages.create(...)

# Extract specific message types
assistant_msg = ResponseParser.extract_assistant_message(response.messages)
tool_calls = ResponseParser.extract_tool_calls(response.messages)
tool_returns = ResponseParser.extract_tool_returns(response.messages)

# Extract all message types
all_messages = ResponseParser.extract_all_message_types(response.messages)
print(all_messages["assistant_messages"])
print(all_messages["tool_calls"])
print(all_messages["tool_returns"])
print(all_messages["reasoning"])
```

## Message Types

Letta agents can produce several message types:

- `assistant_message` - Response from the agent
- `tool_call_message` - Agent calling a tool
- `tool_return_message` - Result from a tool execution
- `reasoning_message` - Agent's reasoning or thoughts
- `usage_statistics` - Token usage information
