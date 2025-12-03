"""Unit tests for utils module."""
import pytest
from unittest.mock import MagicMock
from utils.response_parser import ResponseParser
from utils.logger import get_logger


class TestResponseParser:
    """Tests for ResponseParser class."""

    def test_extract_assistant_message(self, sample_response_messages):
        """Test extracting assistant message from response."""
        messages = sample_response_messages
        result = ResponseParser.extract_assistant_message(messages)

        assert result == "This is the assistant's response."

    def test_extract_assistant_message_empty(self):
        """Test extracting assistant message when none exists."""
        messages = []
        result = ResponseParser.extract_assistant_message(messages)

        assert result is None

    def test_extract_assistant_message_not_first(self):
        """Test extracting assistant message that's not first."""
        mock_msg1 = MagicMock()
        mock_msg1.message_type = "tool_call_message"

        mock_msg2 = MagicMock()
        mock_msg2.message_type = "assistant_message"
        mock_msg2.content = "Response text"

        messages = [mock_msg1, mock_msg2]
        result = ResponseParser.extract_assistant_message(messages)

        assert result == "Response text"

    def test_extract_tool_calls(self, sample_response_messages):
        """Test extracting tool calls from response."""
        messages = sample_response_messages
        result = ResponseParser.extract_tool_calls(messages)

        assert len(result) == 1
        assert result[0]["name"] == "web_search"
        assert result[0]["arguments"] == {"query": "test"}

    def test_extract_tool_calls_multiple(self):
        """Test extracting multiple tool calls."""
        mock_msg = MagicMock()
        mock_msg.message_type = "tool_call_message"

        tool_call1 = MagicMock()
        tool_call1.name = "web_search"
        tool_call1.arguments = {"query": "test"}

        tool_call2 = MagicMock()
        tool_call2.name = "run_code"
        tool_call2.arguments = {"code": "print('hi')"}

        mock_msg.tool_calls = [tool_call1, tool_call2]

        result = ResponseParser.extract_tool_calls([mock_msg])

        assert len(result) == 2
        assert result[0]["name"] == "web_search"
        assert result[1]["name"] == "run_code"

    def test_extract_tool_calls_empty(self):
        """Test extracting tool calls when none exist."""
        mock_msg = MagicMock()
        mock_msg.message_type = "assistant_message"

        result = ResponseParser.extract_tool_calls([mock_msg])

        assert result == []

    def test_extract_tool_returns(self, sample_response_messages):
        """Test extracting tool return values from response."""
        messages = sample_response_messages
        result = ResponseParser.extract_tool_returns(messages)

        assert len(result) == 1
        assert result[0]["tool_name"] == "web_search"
        assert result[0]["return_value"] == "Search results here"

    def test_extract_tool_returns_empty(self):
        """Test extracting tool returns when none exist."""
        mock_msg = MagicMock()
        mock_msg.message_type = "assistant_message"

        result = ResponseParser.extract_tool_returns([mock_msg])

        assert result == []

    def test_extract_all_message_types(self, sample_response_messages):
        """Test extracting all message types at once."""
        messages = sample_response_messages
        result = ResponseParser.extract_all_message_types(messages)

        assert "assistant_messages" in result
        assert "tool_calls" in result
        assert "tool_returns" in result
        assert "reasoning" in result

        assert len(result["assistant_messages"]) == 1
        assert result["assistant_messages"][0] == "This is the assistant's response."

        assert len(result["tool_calls"]) == 1
        assert result["tool_calls"][0]["name"] == "web_search"

        assert len(result["tool_returns"]) == 1
        assert result["tool_returns"][0] == "Search results here"

    def test_extract_all_message_types_with_reasoning(self):
        """Test extracting all message types including reasoning."""
        reasoning_msg = MagicMock()
        reasoning_msg.message_type = "reasoning_message"
        reasoning_msg.reasoning = "Let me think about this..."

        result = ResponseParser.extract_all_message_types([reasoning_msg])

        assert len(result["reasoning"]) == 1
        assert result["reasoning"][0] == "Let me think about this..."

    def test_extract_all_message_types_empty_list(self):
        """Test extracting from empty message list."""
        result = ResponseParser.extract_all_message_types([])

        assert result["assistant_messages"] == []
        assert result["tool_calls"] == []
        assert result["tool_returns"] == []
        assert result["reasoning"] == []

    def test_extract_tool_returns_multiple(self):
        """Test extracting multiple tool returns."""
        msg1 = MagicMock()
        msg1.message_type = "tool_return_message"
        msg1.tool_name = "web_search"
        msg1.tool_return = "Search result 1"

        msg2 = MagicMock()
        msg2.message_type = "tool_return_message"
        msg2.tool_name = "run_code"
        msg2.tool_return = "Code output"

        result = ResponseParser.extract_tool_returns([msg1, msg2])

        assert len(result) == 2
        assert result[0]["tool_name"] == "web_search"
        assert result[1]["tool_name"] == "run_code"

    def test_extract_assistant_message_with_other_types(self):
        """Test extracting assistant message from mixed message types."""
        msgs = []
        
        # Tool call
        msg1 = MagicMock()
        msg1.message_type = "tool_call_message"
        msgs.append(msg1)
        
        # Assistant response
        msg2 = MagicMock()
        msg2.message_type = "assistant_message"
        msg2.content = "Response after tool"
        msgs.append(msg2)
        
        # Tool return
        msg3 = MagicMock()
        msg3.message_type = "tool_return_message"
        msgs.append(msg3)

        result = ResponseParser.extract_assistant_message(msgs)
        assert result == "Response after tool"


class TestLogger:
    """Tests for logger utilities."""

    def test_get_logger_returns_logger(self):
        """Test that get_logger returns a logger instance."""
        logger = get_logger(__name__)

        assert logger is not None
        assert hasattr(logger, "info")
        assert hasattr(logger, "warning")
        assert hasattr(logger, "error")

    def test_get_logger_name(self):
        """Test that logger has correct name."""
        logger = get_logger("test_logger")

        assert logger.name == "test_logger"

    def test_get_logger_custom_level(self):
        """Test logger with custom level."""
        import logging

        logger = get_logger("debug_logger", level=logging.DEBUG)

        assert logger.level == logging.DEBUG

    def test_get_logger_default_level(self):
        """Test logger with default level."""
        import logging

        logger = get_logger("info_logger")

        assert logger.level == logging.INFO
