"""Helper functions for parsing Letta agent responses."""
from typing import List, Dict, Any, Optional


class ResponseParser:
    """Utilities for parsing and processing Letta agent responses."""

    @staticmethod
    def extract_assistant_message(messages: List[Any]) -> Optional[str]:
        """
        Extract assistant message content from response messages.

        Args:
            messages: List of message objects from Letta

        Returns:
            str: Assistant message content or None
        """
        for msg in messages:
            if msg.message_type == "assistant_message":
                return msg.content
        return None

    @staticmethod
    def extract_tool_calls(messages: List[Any]) -> List[Dict[str, Any]]:
        """
        Extract tool calls from response messages.

        Args:
            messages: List of message objects from Letta

        Returns:
            List of tool call information
        """
        tool_calls = []
        for msg in messages:
            if msg.message_type == "tool_call_message":
                for tool_call in msg.tool_calls:
                    tool_calls.append(
                        {
                            "name": tool_call.name,
                            "arguments": tool_call.arguments,
                        }
                    )
        return tool_calls

    @staticmethod
    def extract_tool_returns(messages: List[Any]) -> List[Dict[str, Any]]:
        """
        Extract tool return values from response messages.

        Args:
            messages: List of message objects from Letta

        Returns:
            List of tool return information
        """
        returns = []
        for msg in messages:
            if msg.message_type == "tool_return_message":
                returns.append(
                    {
                        "tool_name": msg.tool_name,
                        "return_value": msg.tool_return,
                    }
                )
        return returns

    @staticmethod
    def extract_all_message_types(messages: List[Any]) -> Dict[str, Any]:
        """
        Extract all message types from response.

        Args:
            messages: List of message objects from Letta

        Returns:
            Dict with categorized messages
        """
        result = {
            "assistant_messages": [],
            "tool_calls": [],
            "tool_returns": [],
            "reasoning": [],
        }

        for msg in messages:
            if msg.message_type == "assistant_message":
                result["assistant_messages"].append(msg.content)
            elif msg.message_type == "tool_call_message":
                result["tool_calls"].extend(
                    [
                        {"name": tc.name, "arguments": tc.arguments}
                        for tc in msg.tool_calls
                    ]
                )
            elif msg.message_type == "tool_return_message":
                result["tool_returns"].append(msg.tool_return)
            elif msg.message_type == "reasoning_message":
                result["reasoning"].append(msg.reasoning)

        return result
